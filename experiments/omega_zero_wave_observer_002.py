#!/usr/bin/env python3
"""Ω-ZERO Wave Observer 002: multi-wave, multi-observer finite audit.

Complex vector amplitudes and linear observers; no quantum-mechanical claim.
"""
import cmath
import math

TOL = 1e-10

def add_vectors(vectors):
    return tuple(sum(v[i] for v in vectors) for i in range(len(vectors[0])))

def close_complex(z, target=0j):
    return abs(z - target) < TOL

def observe(row, vector):
    return sum(row[i] * vector[i] for i in range(len(vector)))

def main():
    passed = 0
    def check(name, condition, detail):
        nonlocal passed
        if not condition:
            raise AssertionError(name)
        passed += 1
        print(f"PASS | {name} | {detail}")

    w1 = (1+0j, 0+0j)
    w2 = (-0.5+0j, 1+0j)
    w3 = (-0.5+0j, -1+0j)
    total_cancel = add_vectors([w1, w2, w3])
    check("01_multiwave_full_cancellation",
          all(close_complex(x) for x in total_cancel)
          and all(any(not close_complex(x) for x in w) for w in [w1,w2,w3]),
          "three nonzero vector amplitudes sum to the zero vector")

    u1 = (0+0j, 1+0j)
    u2 = (0+0j, 2+0j)
    total = add_vectors([u1, u2])
    px = (1+0j, 0+0j)
    py = (0+0j, 1+0j)
    check("02_nonzero_resultant_without_cancellation",
          total == (0j, 3+0j),
          "aligned waves produce a nonzero resultant")

    x_result = observe(px, total)
    y_result = observe(py, total)
    check("03_observer_kernel_zero",
          close_complex(x_result) and close_complex(y_result, 3+0j)
          and any(not close_complex(x) for x in total),
          "X observer is blind while Y observer detects the nonzero resultant")

    m1 = (1+0j, 1+0j)
    m2 = (-1+0j, 1+0j)
    mixed = add_vectors([m1, m2])
    check("04_component_cancellation_plus_observer_zero",
          close_complex(mixed[0]) and close_complex(mixed[1], 2+0j)
          and close_complex(observe(px, mixed)) and any(not close_complex(x) for x in mixed),
          "first component cancels; X observer also returns zero while full vector is nonzero")

    joint = (observe(px, mixed), observe(py, mixed))
    check("05_joint_observer_recovers_residual",
          close_complex(joint[0]) and close_complex(joint[1], 2+0j),
          "joint X/Y readings expose the residual hidden from X alone")

    p2 = (2+0j, 0+0j)
    redundant = (observe(px, mixed), observe(p2, mixed))
    check("06_redundant_observers_remain_blind",
          all(close_complex(x) for x in redundant),
          "two collinear observers both miss the same nonzero residual")

    a = (2*cmath.exp(1j*0), 1+0j)
    b = (2*cmath.exp(1j*math.pi), 3+0j)
    phase_total = add_vectors([a,b])
    check("07_phase_cancel_one_channel",
          close_complex(phase_total[0]) and close_complex(phase_total[1], 4+0j),
          "opposite-phase first-channel amplitudes cancel; second channel remains")

    check("08_phase_zero_and_observer_zero_coexist",
          close_complex(observe(px, phase_total))
          and close_complex(observe(py, phase_total), 4+0j),
          "phase cancellation and observer-relative zero coexist in the same state")

    c = 1*cmath.exp(1j*0)
    d = 1*cmath.exp(1j*(math.pi/2))
    residual = c+d
    check("09_phase_mismatch_nonzero_residual",
          not close_complex(residual) and abs(residual) > 1.0,
          "a phase difference of pi/2 does not cancel equal amplitudes")

    constructive = abs(1+cmath.exp(1j*0))**2
    destructive = abs(1+cmath.exp(1j*math.pi))**2
    check("10_amplitude_then_intensity_order",
          abs(constructive-4.0) < TOL and close_complex(destructive),
          "sum amplitudes first; squared modulus gives 4 or 0")

    check("11_source_zero_vs_projected_zero",
          all(close_complex(x) for x in total_cancel)
          and close_complex(observe(px,total))
          and any(not close_complex(x) for x in total),
          "zero source resultant and projected zero of a nonzero source are distinct")

    check("12_joint_observer_full_rank",
          (observe(px, mixed), observe(py, mixed)) == mixed,
          "independent coordinate observers preserve the complete complex vector")

    print(f"TOTAL: {passed}/12")
    print("RESULT: finite deterministic multi-wave/multi-observer checks passed")
    print("LIMIT: no quantum state, Born rule, or physical law established")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
