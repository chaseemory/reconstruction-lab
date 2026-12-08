// Research driver built from the same FP64 FIR and worker pool as the M1 study.
#define CONTOUR_M1_KERNELS_ONLY
#include "../bench.cpp"
#include <atomic>
#include <chrono>
#include <dlfcn.h>
#include <libproc.h>
#include <mach/mach.h>
#include <map>
#include <set>

// NEON control for the same unpacked column-major panels passed to DGEMM.
// Four output phases share the 8 input rows; 16 independent FP64 vector
// accumulators.
static void panel_neon(const double *x, int ld, const double *h, int taps,
                       double *out, int rows, bool add) {
  for (int p = 0; p < 16; p += 4) {
    int i = 0;
    for (; i + 8 <= rows; i += 8) {
      V acc[4][4]{};
      for (int k = 0; k < taps; ++k) {
        const double *a = x + k * ld + i, *b = h + 16 * k + p;
        V b0 = vld1q_f64(b), b1 = vld1q_f64(b + 2);
#pragma clang loop unroll(full)
        for (int v = 0; v < 4; ++v) {
          V z = vld1q_f64(a + 2 * v);
          acc[0][v] = vfmaq_laneq_f64(acc[0][v], z, b0, 0);
          acc[1][v] = vfmaq_laneq_f64(acc[1][v], z, b0, 1);
          acc[2][v] = vfmaq_laneq_f64(acc[2][v], z, b1, 0);
          acc[3][v] = vfmaq_laneq_f64(acc[3][v], z, b1, 1);
        }
      }
      for (int q = 0; q < 4; ++q)
        for (int v = 0; v < 4; ++v) {
          double *dst = out + rows * (p + q) + i + 2 * v;
          vst1q_f64(dst,
                    add ? vaddq_f64(acc[q][v], vld1q_f64(dst)) : acc[q][v]);
        }
    }
    for (; i < rows; ++i)
      for (int q = 0; q < 4; ++q) {
        double sum = 0;
        for (int k = 0; k < taps; ++k)
          sum = std::fma(x[k * ld + i], h[k * 16 + p + q], sum);
        double &dst = out[rows * (p + q) + i];
        dst = add ? dst + sum : sum;
      }
  }
}

static std::string kind;
static int chunk = 128;
static bool observing = false, decode_operand = false;
static std::mutex sample_lock;
static std::map<uint64_t, std::set<size_t>> cpu_ids;
static void record_cpu() {
  uint64_t tid;
  size_t cpu;
  if (pthread_threadid_np(nullptr, &tid) || pthread_cpu_number_np(&cpu))
    std::abort();
  std::lock_guard guard(sample_lock);
  cpu_ids[tid].insert(cpu);
}

static void panels(const Bank &b, const double *x, double *y, size_t count,
                   Scratch &w) {
  const int group = int(b.group);
  for (size_t base = 0; base < count; base += group) {
    const int frames = std::min<size_t>(group, count - base), rows = 2 * frames;
    size_t offset = 0;
    for (int r = 0; r < group && size_t(r) < b.k; ++r) {
      const int taps = (b.k - 1 - r) / group + 1;
      const double *a = x + 2 * (base + 1 + r), *h = b.residues.data() + offset;
      if (kind == "panel-neon")
        panel_neon(a, 2 * group, h, taps, w.s.data(), rows, r != 0);
      else if (kind == "nt") {
        cblas_dgemm(CblasColMajor, CblasNoTrans, CblasNoTrans, rows, 16, taps,
                    1., a, 2 * group, h, taps, r ? 1. : 0., w.s.data(), rows);
      } else {
        // Short partial dot products. Combine panels from the ends toward
        // the sinc center, then add each completed residue once.
        int lo = 0, hi = taps;
        bool first = true;
        while (lo < hi) {
          bool left = lo < taps - hi + 1;
          int len = std::min(chunk, hi - lo), start = left ? lo : hi - len;
          cblas_dgemm(CblasColMajor, CblasNoTrans, CblasTrans, rows, 16, len,
                      1., a + 2 * group * start, 2 * group, h + 16 * start, 16,
                      0., w.diff.data(), rows);
          for (int i = 0; i < 16 * rows; ++i)
            w.d[i] = first ? w.diff[i] : w.d[i] + w.diff[i];
          if (left)
            lo += len;
          else
            hi -= len;
          first = false;
        }
        for (int i = 0; i < 16 * rows; ++i)
          w.s[i] = r ? w.s[i] + w.d[i] : w.d[i];
      }
      offset += 16 * taps;
    }
    for (int i = 0; i < frames; ++i) {
      double *dst = y + 32 * (base + i);
      std::memcpy(dst, x + 2 * (base + i + b.k / 2), 16);
      for (int p = 1; p < 16; ++p)
        std::memcpy(dst + 2 * p, w.s.data() + rows * p + 2 * i, 16);
    }
  }
}
// Reflection turns the other filter wing into a phase permutation. A reversed
// history gives BLAS a positive leading dimension in that direction as well.
static void wings(const Bank &b, const double *x, double *y, size_t count,
                  Scratch &w) {
  thread_local Vec reverse;
  reverse.resize(2 * (b.k + count));
  for (size_t t = 0; t < b.k + count; ++t)
    vst1q_f64(reverse.data() + 2 * t, vld1q_f64(x + 2 * (b.k + count - 1 - t)));
  size_t half = b.k / 2, group = b.group;
  for (size_t base = 0; base < count; base += group) {
    int frames = std::min(group, count - base), rows = 2 * frames;
    size_t offset = 0;
    for (size_t r = 0; r < group && r < half; ++r) {
      int depth = (half - 1 - r) / group + 1;
      auto multiply = [&](const double *history, double *sums) {
        cblas_dgemm(CblasColMajor, CblasNoTrans, CblasTrans, rows, 16, depth,
                    1., history, 2 * group, b.residues.data() + offset, 16, 0.,
                    sums, rows);
      };
      multiply(x + 2 * (base + 1 + r), w.sum.data());
      multiply(reverse.data() + 2 * (count - base - frames + r), w.diff.data());
      for (int p = 1; p < 16; ++p)
        for (int i = 0; i < frames; ++i) {
          V left = vld1q_f64(w.sum.data() + rows * (16 - p) + 2 * i);
          V right = vld1q_f64(w.diff.data() + rows * p + 2 * (frames - 1 - i));
          double *dest = w.s.data() + rows * p + 2 * i;
          V value = vaddq_f64(left, right);
          vst1q_f64(dest, r ? vaddq_f64(vld1q_f64(dest), value) : value);
        }
      offset += 16 * depth;
    }
    for (int i = 0; i < frames; ++i) {
      double *out = y + 32 * (base + i);
      std::memcpy(out, x + 2 * (base + i + b.k / 2), 16);
      for (int p = 1; p < 16; ++p)
        std::memcpy(out + 2 * p, w.s.data() + rows * p + 2 * i, 16);
    }
  }
}

static void render_part(const Bank &b, const double *x, double *y, size_t n,
                        Scratch &s) {
  if (observing)
    record_cpu();
  if (kind == "neon")
    neon(b, x, y, n);
  else if (kind == "gemm")
    gemm(b, x, y, n, s);
  else if (kind == "stride")
    strided(b, x, y, n, s);
  else if (kind == "wings")
    wings(b, x, y, n, s);
  else if (kind == "hot-gemm") {
    // Reuse one resident panel with the exact full-tile shape and the same
    // number of mult-adds per source frame as stride. Divisible timings only.
    if (n % b.group || b.k % b.group)
      std::abort();
    for (size_t j = 0; j < n; ++j)
      cblas_dgemm(CblasColMajor, CblasNoTrans, CblasTrans, 2 * b.group, 16,
                  b.k / b.group, 1., x, 2 * b.group, b.residues.data(), 16, 0.,
                  s.s.data(), 2 * b.group);
    y[0] = s.s[1];
  } else
    panels(b, x, y, n, s);
  if (observing)
    record_cpu();
}

// Separate diagnostic runs. A sampler inside this process reads only peer
// threads of this benchmark. No suspension, attachment, or external target.
struct Observer {
  std::atomic<bool> done{false};
  std::thread thread;
  std::map<std::pair<std::string, std::string>, unsigned> samples;
  std::set<unsigned> counts;
  unsigned failed = 0;
  void start() {
    thread = std::thread([this] {
      mach_port_t self = pthread_mach_thread_np(pthread_self());
      while (!done.load()) {
        thread_act_array_t ts;
        mach_msg_type_number_t n;
        if (task_threads(mach_task_self(), &ts, &n) != KERN_SUCCESS)
          std::abort();
        counts.insert(n);
        for (unsigned i = 0; i < n; ++i) {
          if (ts[i] != self) {
            arm_thread_state64_t state{};
            mach_msg_type_number_t size = ARM_THREAD_STATE64_COUNT;
            if (thread_get_state(ts[i], ARM_THREAD_STATE64,
                                 (thread_state_t)&state,
                                 &size) == KERN_SUCCESS) {
              auto pc = arm_thread_state64_get_pc(state);
              Dl_info info{};
              if (pc && dladdr(reinterpret_cast<void *>(pc), &info)) {
                uint32_t op;
                std::memcpy(&op, reinterpret_cast<void *>(pc), 4);
                std::string tag = "other";
                if ((op & ~31u) == 0x201140) {
                  tag = "AMX_FMA64";
                  unsigned reg = op & 31;
                  if (decode_operand && reg < 29) {
                    uint64_t operand = state.__x[reg];
                    tag += operand >> 63 ? "_vector" : "_matrix";
                    tag += (operand & (uint64_t(7) << 27))
                               ? "_masked_product_or_sum"
                               : "_multiply_add";
                  }
                } else if ((op & ~1023u) == 0x201000 && ((op >> 5) & 31) <= 22)
                  tag = "other_AMX_family";
                const char *image = std::strrchr(info.dli_fname, '/');
                samples[{image ? image + 1 : info.dli_fname, tag}]++;
              }
            } else
              ++failed;
          }
          mach_port_deallocate(mach_task_self(), ts[i]);
        }
        vm_deallocate(mach_task_self(), (vm_address_t)ts, n * sizeof(thread_t));
        std::this_thread::sleep_for(std::chrono::microseconds(659));
      }
    });
  }
  void finish() {
    done = true;
    thread.join();
    for (auto n : counts)
      std::fprintf(stderr, "thread_count_including_observer,%u\n", n);
    for (auto &[key, n] : samples)
      std::fprintf(stderr, "pc,%s,%s,%u\n", key.first.c_str(),
                   key.second.c_str(), n);
    for (auto &[tid, ids] : cpu_ids) {
      std::fprintf(stderr, "worker_cpu_ids,%llu",
                   static_cast<unsigned long long>(tid));
      for (auto id : ids)
        std::fprintf(stderr, ",%zu", id);
      std::fputc('\n', stderr);
    }
    std::fprintf(stderr, "failed_thread_state_reads,%u\n", failed);
  }
};

static rusage_info_v6 usage() {
  rusage_info_v6 u{};
  if (proc_pid_rusage(getpid(), RUSAGE_INFO_V6,
                      reinterpret_cast<rusage_info_t *>(&u)))
    std::abort();
  return u;
}
static void streaming(const Bank &b, Pool &pool, Vec &x, Vec &y, int block,
                      int loops, bool paced) {
  Vec feed(x.begin(), x.begin() + std::min<size_t>(x.size(), 65536));
  const double tick = tick_us(), budget = block / .048;
  Vec work(loops), delay(loops);
  auto prev = usage();
  double cpu0 = cpu_seconds();
  const auto start = mach_absolute_time();
  for (int j = 0; j < loops; ++j) {
    auto release = start + uint64_t(j * budget / tick);
    if (paced)
      mach_wait_until(release);
    auto t = mach_absolute_time();
    std::memmove(x.data(), x.data() + 2 * block, 2 * b.k * sizeof(double));
    for (int i = 0; i < 2 * block; ++i)
      x[2 * b.k + i] = feed[(size_t(j) * 2 * block + i) % feed.size()];
    pool.render(x.data(), y.data(), block);
    auto end = mach_absolute_time();
    work[j] = (end - t) * tick;
    delay[j] = paced ? (end - release) * tick : work[j];
  }
  double wall = (mach_absolute_time() - start) * tick * 1e-6,
         cpu = cpu_seconds() - cpu0;
  auto after = usage();
  uint64_t pt = after.ri_user_ptime - prev.ri_user_ptime +
                after.ri_system_ptime - prev.ri_system_ptime;
  uint64_t total = after.ri_user_time - prev.ri_user_time +
                   after.ri_system_time - prev.ri_system_time;
  std::sort(work.begin(), work.end());
  double mean = 0;
  for (double us : work)
    mean += us / loops;
  std::printf("%.8f,%.8f,%llu,%llu,%.8f,%.8f,%.8f,%.8f,%.12g\n", wall, cpu,
              (unsigned long long)pt, (unsigned long long)total, mean,
              work[size_t(std::ceil(.99 * loops)) - 1],
              *std::max_element(delay.begin(), delay.end()), tick, y[7]);
}

int main(int argc, char **argv) {
  if (argc != 10)
    return 2;
  // bank kernel workers block loops bench|profile|render input|- output|- chunk
  Bank b(argv[1]);
  kind = argv[2];
  int workers = std::stoi(argv[3]), block = std::stoi(argv[4]),
      loops = std::stoi(argv[5]);
  std::string mode = argv[6];
  chunk = std::stoi(argv[9]);
  decode_operand = mode == "profile-detail";
  observing = mode == "profile" || decode_operand;
  if (chunk < 1 || workers < 1 || workers > 4 || block < 1 || loops < 1 ||
      (kind != "neon" && kind != "gemm" && kind != "stride" &&
       kind != "partial" && kind != "panel-neon" && kind != "nt" &&
       kind != "hot-gemm" && kind != "wings"))
    return 2;
  if (kind == "wings") {
    std::string path = argv[1];
    Vec h(16 * b.k + 1);
    std::ifstream file(path.substr(0, path.rfind('.')) + ".f64",
                       std::ios::binary);
    if (!file.read(reinterpret_cast<char *>(h.data()), h.size() * 8))
      return 3;
    for (size_t r = 0; r < b.group; ++r)
      for (size_t e = r; e < b.k / 2; e += b.group) {
        b.residues.push_back(0.);
        for (int p = 1; p < 16; ++p)
          b.residues.push_back(h[16 * e + p]);
      }
  } else if (kind != "neon" && kind != "gemm")
    b.prepare_residues(argv[1]);
  if (kind == "nt") {
    Vec column(b.residues.size());
    size_t index = 0;
    for (size_t r = 0; r < b.group && r < b.k; ++r) {
      size_t taps = (b.k - 1 - r) / b.group + 1;
      for (size_t t = 0; t < taps; ++t)
        for (int p = 0; p < 16; ++p)
          column[index + p * taps + t] = b.residues[index + 16 * t + p];
      index += 16 * taps;
    }
    b.residues.swap(column);
  }
  configure();
  Pool pool(b, workers, kind, render_part);
  Vec x(2 * (b.k + block)), y(32 * block);
  uint64_t seed = 1298765;
  for (double &v : x) {
    seed ^= seed << 13;
    seed ^= seed >> 7;
    seed ^= seed << 17;
    v = double(int32_t(seed >> 32)) / 2147483648.;
  }
  if (mode == "render") {
    std::ifstream in(argv[7], std::ios::binary);
    if (!in.read((char *)x.data(), x.size() * 8))
      return 3;
    pool.render(x.data(), y.data(), block);
    std::ofstream out(argv[8], std::ios::binary);
    return out.write((char *)y.data(), y.size() * 8) ? 0 : 4;
  }
  // Constant, hot input block isolates the kernel and persistent-pool handoff.
  for (int z = 0; z < 6; ++z)
    pool.render(x.data(), y.data(), block);
  if (mode == "paced" || mode == "account") {
    streaming(b, pool, x, y, block, loops, mode == "paced");
    return 0;
  }
  Observer obs;
  if (observing)
    obs.start();
  double tick = tick_us(), cpu = cpu_seconds();
  auto start = mach_absolute_time();
  for (int z = 0; z < loops; ++z)
    pool.render(x.data(), y.data(), block);
  double wall = (mach_absolute_time() - start) * tick * 1e-6;
  cpu = cpu_seconds() - cpu;
  if (observing)
    obs.finish();
  std::printf("%.9f,%.9f,%.12g\n", wall, cpu, y[y.size() / 2 + 7]);
}
