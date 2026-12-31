#!/usr/bin/env python3
"""Ω-ZERO wave/observer bridge 001.

Finite deterministic complex-amplitude and linear-observation checks.
No quantum measurement or physical claim is made.
"""
import cmath
import math

TOL = 1e-10

def close(a, b=0j):
    return abs(a - b) < TOL

def main():
    passed = 0
    def check(name, condition, detail):
        nonlocal passed
        if not condition:
            raise AssertionError(name)
        passed += 1
        print(f"PASS | {name} | {detail}")

    # 1. Observer-relative zero: nonzero vector lies in observer kernel.
    delta = (0.0, 8.0)
    px = (1.0, 0.0)
    py = (0.0, 1.0)
    obs_x = px[0] * delta[0] + px[1] * delta[1]
    obs_y = py[0] * delta[0] + py[1] * delta[1]
    check("01_observer_relative_zero",
          delta != (0.0, 0.0) and obs_x == 0.0,
          "nonzero source difference is invisible to the X projection")

    # 2. Independent observer detects the same difference.
    check("02_independent_observer_detects",
          obs_y == 8.0,
          "Y projection detects the difference hidden from X")

    # 3. Equal nonzero scalar contributions cancel.
    a = 3.0 + 0.0j
    b = -3.0 + 0.0j
    check("03_scalar_compensation",
          abs(a) > 0 and abs(b) > 0 and close(a + b),
          "two nonzero real contributions sum to zero")

    # 4. Equal amplitudes and phase separation pi cancel.
    amp = 2.5
    psi1 = amp * cmath.exp(1j * 0.0)
    psi2 = amp * cmath.exp(1j * math.pi)
    check("04_phase_cancellation",
          abs(psi1) > 0 and abs(psi2) > 0 and close(psi1 + psi2),
          "equal magnitudes with phase difference pi cancel")

    # 5. Unequal amplitudes do not cancel at phase difference pi.
    psi3 = 2.0 * cmath.exp(1j * 0.0)
    psi4 = 1.0 * cmath.exp(1j * math.pi)
    check("05_unequal_amplitudes_residual",
          close(psi3 + psi4, 1.0 + 0j),
          "opposite phases leave a residual equal to magnitude difference")

    # 6. Phase difference controls resultant intensity.
    p = 1.0
    q = 1.0
    def intensity(phi):
        z = p + q * cmath.exp(1j * phi)
        return abs(z) ** 2
    check("06_constructive_vs_destructive",
          close(intensity(0.0), 4.0) and close(intensity(math.pi), 0.0),
          "same amplitudes yield maximum at phase 0 and zero at phase pi")

    # 7. General two-wave intensity identity.
    phi = 0.73
    lhs = abs(p + q * cmath.exp(1j * phi)) ** 2
    rhs = p*p + q*q + 2*p*q*math.cos(phi)
    check("07_interference_identity",
          abs(lhs - rhs) < TOL,
          "intensity equals p^2+q^2+2pq cos(phi)")

    # 8. Zero intensity iff scalar complex resultant is zero.
    z = psi1 + psi2
    check("08_intensity_zero_equivalence",
          close(z) and close(abs(z) ** 2),
          "for scalar complex amplitude, zero intensity iff resultant amplitude is zero")

    # 9. Common typed zero-set schema can describe different maps.
    # Observer: P(v)=v_x. Interference: S(a,b)=a+b.
    observer_zero = (delta[0] == 0.0)
    interference_zero = close(psi1 + psi2)
    check("09_common_zero_preimage_schema",
          observer_zero and interference_zero,
          "both are preimages of their codomain zero under different typed maps")

    # 10. The zero mechanisms are not interchangeable.
    check("10_distinct_zero_conditions",
          (obs_x == 0.0 and delta != (0.0, 0.0))
          and close(psi1 + psi2)
          and abs(psi1) > 0 and abs(psi2) > 0,
          "projection kernel and destructive superposition have different causes")

    print(f"TOTAL: {passed}/10")
    print("RESULT: finite deterministic bridge checks passed")
    print("LIMIT: no quantum state, Born rule, noncommuting measurement, or physical law established")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
