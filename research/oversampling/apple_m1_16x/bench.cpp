// Standalone M1 experiment. Each phase is a direct FIR dot product.
#define ACCELERATE_NEW_LAPACK
#include <Accelerate/Accelerate.h>
#include <algorithm>
#include <arm_neon.h>
#include <array>
#include <cmath>
#include <condition_variable>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <mach/mach_time.h>
#include <memory>
#include <mutex>
#include <pthread/qos.h>
#include <string>
#include <sys/resource.h>
#include <thread>
#include <vector>
using Vec = std::vector<double>;
struct Bank {
  size_t k;
  Vec packed, residues;
  size_t group = 32;
  void prepare_residues(const std::string &file) {
    Vec h(16 * k + 1);
    std::ifstream f(file.substr(0, file.rfind('.')) + ".f64", std::ios::binary);
    if (!f.read(reinterpret_cast<char *>(h.data()), h.size() * sizeof(double)))
      std::abort();
    residues.reserve(k * 16);
    for (size_t r = 0; r < group; ++r)
      for (size_t j = r; j < k; j += group) {
        residues.push_back(0.);
        for (int p = 1; p < 16; ++p)
          residues.push_back(h[16 * (k - 1 - j) + p]);
      }
  }
  explicit Bank(const char *file) {
    std::ifstream f(file, std::ios::binary | std::ios::ate);
    auto bytes = f.tellg();
    if (bytes <= 0 || size_t(bytes) % 128)
      std::abort();
    packed.resize(size_t(bytes) / 8);
    f.seekg(0);
    if (!f.read(reinterpret_cast<char *>(packed.data()), bytes))
      std::abort();
    k = packed.size() / 8;
  }
};
static void configure() {
  if (pthread_set_qos_class_self_np(QOS_CLASS_USER_INITIATED, 0) ||
      BLASSetThreading(BLAS_THREADING_SINGLE_THREADED) ||
      BLASGetThreading() != BLAS_THREADING_SINGLE_THREADED)
    std::abort();
}
static double cpu_seconds() {
  rusage u{};
  getrusage(RUSAGE_SELF, &u);
  return u.ru_utime.tv_sec + u.ru_stime.tv_sec +
         (u.ru_utime.tv_usec + u.ru_stime.tv_usec) * 1e-6;
}
static double tick_us() {
  mach_timebase_info_data_t t;
  mach_timebase_info(&t);
  return double(t.numer) / t.denom / 1000.;
}
using V = float64x2_t;
// Eight neighboring phase lanes: seven mirrored pairs and the self-mirrored
// half phase.
static void neon(const Bank &b, const double *x, double *y, size_t count) {
  for (size_t i = 0; i < count; ++i) {
    V sl[4]{}, sr[4]{}, dl[4]{}, dr[4]{};
    for (size_t j = 0; j < b.k / 2; ++j) {
      V f = vld1q_f64(x + 2 * (i + 1 + j)),
        g = vld1q_f64(x + 2 * (i + b.k - j));
      V sum = vaddq_f64(f, g), diff = vsubq_f64(f, g);
      const double *c = b.packed.data() + 16 * j;
#pragma clang loop unroll(full)
      for (int v = 0; v < 4; ++v) {
        V p = vld1q_f64(c + 2 * v), q = vld1q_f64(c + 8 + 2 * v);
        sl[v] = vfmaq_laneq_f64(sl[v], p, sum, 0);
        sr[v] = vfmaq_laneq_f64(sr[v], p, sum, 1);
        dl[v] = vfmaq_laneq_f64(dl[v], q, diff, 0);
        dr[v] = vfmaq_laneq_f64(dr[v], q, diff, 1);
      }
    }
    double *out = y + 32 * i;
    std::memcpy(out, x + 2 * (i + b.k / 2), 16);
    for (int v = 0; v < 4; ++v) {
      double lo[4], hi[4];
      float64x2x2_t pos{vaddq_f64(sl[v], dl[v]), vaddq_f64(sr[v], dr[v])};
      vst2q_f64(lo, pos);
      float64x2x2_t neg{vsubq_f64(sl[v], dl[v]), vsubq_f64(sr[v], dr[v])};
      vst2q_f64(hi, neg);
      for (int a = 0; a < 2; ++a) {
        int phase = 1 + 2 * v + a;
        std::memcpy(out + 2 * phase, lo + 2 * a, 16);
        if (phase != 8)
          std::memcpy(out + 2 * (16 - phase), hi + 2 * a, 16);
      }
    }
  }
}
struct Scratch {
  static constexpr int tile = 256, time_tile = 64;
  Vec sum, diff, s, d;
  Scratch(size_t group)
      : sum(2 * time_tile * tile), diff(sum.size()),
        s(std::max<size_t>(16 * time_tile, 32 * group)), d(s.size()) {}
};
// Matrices collect independent time instants and stereo channels. The K
// dimension still runs over every tap pair; no transform, rate cascade or
// approximate pruning.
static void gemm(const Bank &bank, const double *x, double *y, size_t count,
                 Scratch &w) {
  for (size_t base = 0; base < count; base += Scratch::time_tile) {
    int frames = int(std::min<size_t>(Scratch::time_tile, count - base)),
        m = 2 * frames;
    for (size_t off = 0; off < bank.k / 2; off += Scratch::tile) {
      int taps = int(std::min<size_t>(Scratch::tile, bank.k / 2 - off));
      for (int j = 0; j < taps; ++j) {
        const double *left = x + 2 * (base + off + j + 1),
                     *right = x + 2 * (base + bank.k - off - j);
        double *s = w.sum.data() + m * j, *d = w.diff.data() + m * j;
        for (int lane = 0; lane < m; ++lane) {
          s[lane] = left[lane] + right[lane];
          d[lane] = left[lane] - right[lane];
        }
      }
      const double *c = bank.packed.data() + 16 * off;
      cblas_dgemm(CblasColMajor, CblasNoTrans, CblasTrans, m, 8, taps, 1.,
                  w.sum.data(), m, c, 16, off ? 1. : 0., w.s.data(), m);
      cblas_dgemm(CblasColMajor, CblasNoTrans, CblasTrans, m, 8, taps, 1.,
                  w.diff.data(), m, c + 8, 16, off ? 1. : 0., w.d.data(), m);
    }
    for (int i = 0; i < frames; ++i) {
      double *out = y + 32 * (base + i);
      std::memcpy(out, x + 2 * (base + i + bank.k / 2), 16);
      for (int p = 1; p <= 8; ++p) {
        V s = vld1q_f64(w.s.data() + m * (p - 1) + 2 * i),
          d = vld1q_f64(w.d.data() + m * (p - 1) + 2 * i);
        vst1q_f64(out + 2 * p, vaddq_f64(s, d));
        if (p < 8)
          vst1q_f64(out + 2 * (16 - p), vsubq_f64(s, d));
      }
    }
  }
}
// Group lags by their remainder modulo the number of source instants in a tile.
// Each residue presents a contiguous stereo panel to BLAS without copying
// history.
static void strided(const Bank &bank, const double *x, double *y, size_t count,
                    Scratch &w) {
  const int group = int(bank.group);
  for (size_t base = 0; base < count; base += group) {
    int frames = std::min<size_t>(count - base, group), rows = 2 * frames;
    size_t offset = 0;
    for (size_t r = 0; r < bank.group && r < bank.k; ++r) {
      int taps = (bank.k - 1 - r) / group + 1;
      cblas_dgemm(CblasColMajor, CblasNoTrans, CblasTrans, rows, 16, taps, 1.,
                  x + 2 * (base + 1 + r), 2 * group,
                  bank.residues.data() + offset, 16, r ? 1. : 0., w.s.data(),
                  rows);
      offset += 16 * taps;
    }
    for (int i = 0; i < frames; ++i) {
      double *out = y + 32 * (base + i);
      std::memcpy(out, x + 2 * (base + i + bank.k / 2), 16);
      for (int p = 1; p < 16; ++p)
        std::memcpy(out + 2 * p, w.s.data() + rows * p + 2 * i, 16);
    }
  }
}
using ExtraKernel = void (*)(const Bank &, const double *, double *, size_t, Scratch &);
struct Pool {
  ExtraKernel extra;
  const Bank &bank;
  const int workers;
  const std::string kind;
  const double *x = nullptr;
  double *y = nullptr;
  size_t count = 0;
  std::mutex lock;
  std::condition_variable start, finish;
  size_t epoch = 0;
  int pending = 0;
  bool stop = false;
  std::vector<std::thread> threads;
  std::vector<Scratch> scratch;
  Pool(const Bank &b, int n, std::string mode, ExtraKernel fn = nullptr)
      : extra(fn), bank(b), workers(n), kind(mode), scratch(n, Scratch(b.group)) {
    for (int id = 1; id < n; ++id)
      threads.emplace_back([this, id] {
        configure();
        size_t seen = 0;
        std::unique_lock guard(lock);
        for (;;) {
          start.wait(guard, [&] { return stop || seen != epoch; });
          if (stop)
            break;
          seen = epoch;
          guard.unlock();
          part(id);
          guard.lock();
          if (--pending == 0)
            finish.notify_one();
        }
      });
  }
  void part(int id) {
    size_t a = count * id / workers, b = count * (id + 1) / workers;
    if (a == b)
      return;
    if (extra)
      extra(bank, x + 2 * a, y + 32 * a, b - a, scratch[id]);
    else if (kind == "neon")
      neon(bank, x + 2 * a, y + 32 * a, b - a);
    else if (kind == "stride")
      strided(bank, x + 2 * a, y + 32 * a, b - a, scratch[id]);
    else
      gemm(bank, x + 2 * a, y + 32 * a, b - a, scratch[id]);
  }
  void render(const double *in, double *out, size_t n) {
    if (workers == 1) {
      x = in;
      y = out;
      count = n;
      part(0);
      return;
    }
    {
      std::lock_guard guard(lock);
      x = in;
      y = out;
      count = n;
      pending = workers - 1;
      ++epoch;
    }
    start.notify_all();
    part(0);
    std::unique_lock guard(lock);
    finish.wait(guard, [&] { return pending == 0; });
  }
  ~Pool() {
    {
      std::lock_guard guard(lock);
      stop = true;
    }
    start.notify_all();
    for (auto &t : threads)
      t.join();
  }
};
#ifndef CONTOUR_M1_KERNELS_ONLY
int main(int argc, char **argv) {
  if (argc < 8)
    return 2;
  Bank bank(argv[1]);
  std::string kernel = argv[2];
  int workers = atoi(argv[3]), block = atoi(argv[4]), loops = atoi(argv[5]);
  bool paced = atoi(argv[6]) != 0;
  std::string mode = argv[7];
  if ((kernel != "neon" && kernel != "gemm" && kernel != "stride") ||
      workers < 1 || workers > 4 || block < 1 || loops < 1)
    return 2;
  if (kernel == "stride") {
    if (const char *value = std::getenv("CONTOUR_M1_GROUP"))
      bank.group = std::stoul(value);
    if (bank.group < 1 || bank.group > 256)
      return 2;
    bank.prepare_residues(argv[1]);
  }
  configure();
  Pool pool(bank, workers, kernel);
  double tick = tick_us();
  Vec history(2 * (bank.k + block)), output(32 * block), source(2 * 32768);
  uint64_t seed = 12345678;
  for (auto &v : source) {
    seed ^= seed << 13;
    seed ^= seed >> 7;
    seed ^= seed << 17;
    v = double(int32_t(seed >> 32)) / 2147483648.;
  }
  for (size_t i = 0; i < 2 * bank.k; ++i)
    history[2 * block + i] = source[i % source.size()];
  std::ofstream impulse;
  if (mode == "impulse" && argc == 9) {
    impulse.open(argv[8], std::ios::binary);
    std::fill(history.begin(), history.end(), 0.);
  }
  std::vector<double> times, lags;
  times.reserve(loops);
  lags.reserve(loops);
  double check = 0, budget = block / 0.048, cpu0 = 0;
  uint64_t origin = 0;
  int miss = 0;
  for (int z = -32; z < loops; z++) {
    if (z == 0) {
      cpu0 = cpu_seconds();
      origin = mach_absolute_time();
    }
    uint64_t release = origin + (z < 0 ? 0 : uint64_t(z * budget / tick));
    if (paced && z >= 0)
      mach_wait_until(release);
    uint64_t before = mach_absolute_time();
    std::memmove(history.data(), history.data() + 2 * block,
                 2 * bank.k * sizeof(double));
    for (int i = 0; i < block; ++i) {
      size_t j = (size_t(z + 32) * block + i) % 32768;
      std::memcpy(history.data() + 2 * (bank.k + i), source.data() + 2 * j, 16);
    }
    if (mode == "impulse") {
      std::fill(history.begin() + 2 * bank.k, history.end(), 0.);
      if (z == 0) {
        history[2 * bank.k] = 1.;
        history[2 * bank.k + 1] = -.5;
      }
    }
    pool.render(history.data(), output.data(), block);
    check += output[(size_t(z + 32) * 71) % output.size()];
    uint64_t end = mach_absolute_time();
    if (z >= 0) {
      if (mode == "impulse")
        impulse.write(reinterpret_cast<char *>(output.data()),
                      output.size() * sizeof(double));
      double work = (end - before) * tick,
             lag = paced ? (end - release) * tick : work;
      times.push_back(work);
      lags.push_back(lag);
      miss += lag > budget;
    }
  }
  double duration = (mach_absolute_time() - origin) * tick,
         cpu = cpu_seconds() - cpu0;
  if (mode == "dump" && argc == 9) {
    std::ofstream f(argv[8], std::ios::binary);
    f.write(reinterpret_cast<char *>(history.data()), history.size() * 8);
    f.write(reinterpret_cast<char *>(output.data()), output.size() * 8);
  }
  if (mode == "trace" && argc == 9) {
    std::ofstream f(argv[8]);
    for (int i = 0; i < loops; ++i)
      f << times[i] << ',' << lags[i] << '\n';
  }
  std::sort(times.begin(), times.end());
  std::sort(lags.begin(), lags.end());
  auto at = [&](const auto &v, double q) {
    return v[std::min<size_t>(v.size() - 1,
                              size_t(std::ceil(q * v.size()) - 1))];
  };
  std::printf(
      "%zu,%s,%d,%d,%d,%d,%.4f,%.4f,%.4f,%.4f,%.4f,%.4f,%d,%.5f,%.5f,%.12g\n",
      bank.k, kernel.c_str(), workers, block, loops, int(paced), budget,
      at(times, .5), at(times, .99), times.back(), at(lags, .99), lags.back(),
      miss, duration / (budget * loops), cpu / (budget * loops * 1e-6), check);
}
#endif
