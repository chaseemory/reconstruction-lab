// Faster equivalent of phase1_filter_design/generate.py for the long finalist.
// Build rounded canonical taps and folded phase weights from the same MPFR
// values.
#include <mpfr.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define R MPFR_RNDN
enum { bits = 224, order = 100 };
static mpfr_t series[order + 1];

static void bessel_series(mpfr_t result, const mpfr_t argument) {
  mpfr_set(result, series[order], R);
  for (int n = order - 1; n >= 0; --n)
    mpfr_fma(result, result, argument, series[n], R);
}

int main(int argc, char **argv) {
  if (argc != 4)
    return 2;
  const size_t k = strtoul(argv[1], NULL, 10);
  if (!k || k % 2 || k > 1000000)
    return 2;
  const size_t mid = 8 * k, length = 2 * mid + 1;
  FILE *raw = fopen(argv[2], "wb"), *packed = fopen(argv[3], "wb");
  double *h = calloc(length, sizeof(double));
  if (!raw || !packed || !h)
    return 1;
  mpfr_t angle[32], phase[16], z, scale, norm, constant, value;
  mpfr_inits2(bits, z, scale, norm, constant, value, (mpfr_ptr)0);
  for (int n = 0; n <= order; ++n) {
    mpfr_init2(series[n], bits);
    if (n)
      mpfr_div_ui(series[n], series[n - 1], n * n, R);
    else
      mpfr_set_ui(series[n], 1, R);
  }
  mpfr_set_ui(z, 324, R);
  bessel_series(norm, z);
  mpfr_const_pi(constant, R);
  mpfr_mul(constant, constant, norm, R);
  mpfr_ui_div(constant, 16, constant, R);
  mpfr_set_ui(scale, 324, R);
  mpfr_div_ui(scale, scale, mid * mid, R);
  for (int p = 0; p < 32; ++p) {
    mpfr_init2(angle[p], bits);
    mpfr_set_ui(z, p, R);
    mpfr_div_ui(z, z, 16, R);
    mpfr_sinpi(angle[p], z, R);
    mpfr_mul(angle[p], angle[p], constant, R);
  }
  for (int p = 0; p < 16; ++p)
    mpfr_init2(phase[p], bits);
  for (size_t j = 0; j < k / 2; ++j) {
    double pair[16] = {0};
    for (int p = 1; p < 16; ++p) {
      size_t index = 16 * j + p, t = mid - index;
      mpfr_mul_ui(z, scale, (mid - t) * (mid + t), R);
      bessel_series(phase[p], z);
      mpfr_mul(phase[p], phase[p], angle[t % 32], R);
      mpfr_div_ui(phase[p], phase[p], t, R);
      h[index] = h[length - 1 - index] = mpfr_get_d(phase[p], R);
    }
    for (int p = 1; p < 8; ++p) {
      mpfr_add(value, phase[16 - p], phase[p], R);
      mpfr_div_2ui(value, value, 1, R);
      pair[p - 1] = mpfr_get_d(value, R);
      mpfr_sub(value, phase[16 - p], phase[p], R);
      mpfr_div_2ui(value, value, 1, R);
      pair[p + 7] = mpfr_get_d(value, R);
    }
    pair[7] = mpfr_get_d(phase[8], R);
    if (fwrite(pair, sizeof(double), 16, packed) != 16)
      return 1;
  }
  h[mid] = 1.;
  if (fwrite(h, sizeof(double), length, raw) != length)
    return 1;
  return fclose(raw) || fclose(packed);
}
