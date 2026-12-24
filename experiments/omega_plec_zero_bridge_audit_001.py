#!/usr/bin/env python3
"""Finite audit for the working Ω × PLEC sign algebra.

Standard library only. This script does not simulate graph dynamics.
"""
from itertools import product
import cmath
import json
import math

SIGNS = ("+", "-", "|")
SIGN_INDEX = {sign: index for index, sign in enumerate(SIGNS)}
ZERO = ("0", 0)


def add(a, b):
    """Magnitude-dominance addition used in the research note."""
    sa, ma = a
    sb, mb = b
    if sa == "0":
        return b
    if sb == "0":
        return a
    if sa == sb:
        return (sa, ma + mb)
    if ma > mb:
        return (sa, ma - mb)
    if mb > ma:
        return (sb, mb - ma)
    return ZERO


def multiply(a, b):
    """Cyclic sign multiplication; magnitudes multiply ordinarily."""
    sa, ma = a
    sb, mb = b
    if sa == "0" or sb == "0":
        return ZERO
    sign = SIGNS[(SIGN_INDEX[sa] + SIGN_INDEX[sb]) % 3]
    return (sign, ma * mb)


def run():
    nonzero_domain = [
        (sign, magnitude)
        for sign in SIGNS
        for magnitude in range(1, 5)
    ]
    domain_with_zero = [ZERO] + nonzero_domain

    triples = list(product(nonzero_domain, repeat=3))
    add_counterexamples = [
        (a, b, c)
        for a, b, c in triples
        if add(add(a, b), c) != add(a, add(b, c))
    ]
    mul_counterexamples = [
        (a, b, c)
        for a, b, c in triples
        if multiply(multiply(a, b), c) != multiply(a, multiply(b, c))
    ]

    distributivity_triples = list(product(domain_with_zero, repeat=3))
    distributivity_counterexamples = [
        (a, b, c)
        for a, b, c in distributivity_triples
        if multiply(a, add(b, c)) != add(multiply(a, b), multiply(a, c))
    ]

    omega = cmath.exp(2j * math.pi / 3)
    roots = (1 + 0j, omega, omega ** 2)
    pair_sum = roots[0] + roots[1]
    pair_sum_is_original_ray = any(
        abs(pair_sum - root) < 1e-10 for root in roots
    )

    return {
        "working_model": {
            "addition": "same-sign magnitudes add; unlike signs cancel by magnitude dominance; equal unlike magnitudes return zero",
            "multiplication": "sign indices add modulo 3; magnitudes multiply",
            "tested_magnitude_range": [1, 4],
        },
        "addition_associativity": {
            "triples_tested": len(triples),
            "counterexamples": len(add_counterexamples),
            "fraction": len(add_counterexamples) / len(triples),
            "example": {
                "a": ["+", 1],
                "b": ["-", 1],
                "c": ["|", 1],
                "left": list(add(add(("+", 1), ("-", 1)), ("|", 1))),
                "right": list(add(("+", 1), add(("-", 1), ("|", 1)))),
            },
        },
        "multiplication_associativity": {
            "triples_tested": len(triples),
            "counterexamples": len(mul_counterexamples),
        },
        "left_distributivity": {
            "triples_tested": len(distributivity_triples),
            "counterexamples": len(distributivity_counterexamples),
            "scope": "finite exhaustive check over zero plus signs with magnitudes 1..4",
        },
        "cube_root_geometry": {
            "omega_cubed_abs_error": abs(omega ** 3 - 1),
            "three_root_sum_abs_error": abs(sum(roots)),
            "pair_sum_is_one_of_three_original_rays": pair_sum_is_original_ray,
            "pair_sum": [pair_sum.real, pair_sum.imag],
        },
    }


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))
