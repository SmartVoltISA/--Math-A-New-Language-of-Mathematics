"""
Ω-ZERO: typed mathematical zero classifier
Version: 0.1
Purpose: calculate selected zero conditions while preserving their types.
Requirements: pip install sympy
Run: python experiments/omega_zero_classifier_v0_1.py
"""

from dataclasses import dataclass
from typing import Optional
import sympy as sp


@dataclass
class ZeroResult:
    category: str
    condition: str
    solution_or_result: str
    count: Optional[int]
    status: str
    note: str = ""


def count_solution_set(solution_set):
    """Count exact finite solutions; None means not finitely enumerated here."""
    if solution_set is sp.S.EmptySet:
        return 0
    if isinstance(solution_set, sp.FiniteSet):
        return len(solution_set)
    return None


def scalar_function_zeros(expr, variable, domain=sp.S.Reals):
    """Solve expr == 0 exactly on a declared domain."""
    expr = sp.sympify(expr)
    solution = sp.solveset(sp.Eq(expr, 0), variable, domain=domain)
    count = count_solution_set(solution)
    status = "FINITE" if count is not None else "INFINITE_OR_NOT_FINITELY_ENUMERABLE"
    return ZeroResult("FUNCTION_ZERO", f"{sp.sstr(expr)} = 0",
                      sp.sstr(solution), count, status, f"Domain: {domain}")


def vector_zero(vector):
    values = [sp.sympify(v) for v in vector]
    is_zero = all(v == 0 for v in values)
    return ZeroResult("ZERO_VECTOR", "Every component equals zero",
                      str(is_zero), 1 if is_zero else 0,
                      "ZERO_OBJECT" if is_zero else "NONZERO_OBJECT",
                      f"Components: {values}")


def matrix_zero(matrix):
    M = sp.Matrix(matrix)
    is_zero = all(entry == 0 for entry in M)
    return ZeroResult("ZERO_MATRIX", "Every matrix entry equals zero",
                      str(is_zero), 1 if is_zero else 0,
                      "ZERO_OBJECT" if is_zero else "NONZERO_OBJECT",
                      f"Shape: {M.rows} x {M.cols}")


def balance_zero(contributions):
    values = [sp.sympify(v) for v in contributions]
    total = sp.simplify(sum(values, sp.Integer(0)))
    is_zero = (total == 0)
    return ZeroResult("BALANCE_ZERO", "Sum of contributions equals zero",
                      sp.sstr(total), 1 if is_zero else 0,
                      "BALANCED" if is_zero else "UNBALANCED",
                      f"Contributions: {values}")


def cycle_closure(initial_state, final_state):
    initial = sp.Matrix(initial_state)
    final = sp.Matrix(final_state)
    if initial.shape != final.shape:
        raise ValueError("Initial and final states must have equal dimensions.")
    difference = final - initial
    is_closed = all(sp.simplify(v) == 0 for v in difference)
    return ZeroResult("CYCLE_CLOSURE",
                      "Final state minus initial state equals zero",
                      sp.sstr(difference), 1 if is_closed else 0,
                      "CLOSED" if is_closed else "NOT_CLOSED",
                      "Exact state equality; numerical closure needs a declared tolerance.")


def run_tests():
    x = sp.symbols("x", real=True)
    tests = [
        ("linear root", scalar_function_zeros(x - 5, x), 1),
        ("quadratic roots", scalar_function_zeros(x**2 - 4, x), 2),
        ("bounded sine roots", scalar_function_zeros(
            sp.sin(x), x, sp.Interval(-2*sp.pi, 2*sp.pi)), 5),
        ("derivative roots", scalar_function_zeros(
            sp.diff(x**3 - 3*x, x), x), 2),
        ("zero vector", vector_zero([0, 0, 0]), 1),
        ("nonzero vector", vector_zero([0, 1, 0]), 0),
        ("zero matrix", matrix_zero([[0, 0], [0, 0]]), 1),
        ("balanced sum", balance_zero([7, -7]), 1),
        ("unbalanced sum", balance_zero([7, -5]), 0),
        ("closed cycle", cycle_closure([1, 2], [1, 2]), 1),
        ("open cycle", cycle_closure([1, 2], [1, 3]), 0),
    ]
    passed = 0
    for name, result, expected in tests:
        ok = result.count == expected
        passed += int(ok)
        print(f"{'PASS' if ok else 'FAIL'} | {name:20} | expected={expected} actual={result.count}")
    print(f"\nTESTS: {passed}/{len(tests)} passed")
    return passed == len(tests)


if __name__ == "__main__":
    raise SystemExit(0 if run_tests() else 1)
