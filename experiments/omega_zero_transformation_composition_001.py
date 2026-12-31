#!/usr/bin/env python3
"""Ω-ZERO transformation-composition audit v0.1.
Finite exact examples of preservation, collapse and preimage composition.
"""
def main():
    passed = 0
    def test(name, condition, note):
        nonlocal passed
        if not condition:
            raise AssertionError(name)
        passed += 1
        print(f"PASS | {name} | {note}")

    f = lambda x: 2*x + 3
    test("01 injective_affine_distinction", f(1) != f(2),
         "injective affine map preserves distinction")
    test("02 affine_zero_preimage", f(-1.5) == 0,
         "zero of a mapped value need not mean zero input")

    p = lambda xy: xy[0]
    g = lambda x: x*x + 1
    x, y = (4, 1), (4, 99)
    test("03 projection_noninjective", x != y and p(x) == p(y),
         "projection identifies distinct source states")
    test("04 postcomposition_cannot_restore", g(p(x)) == g(p(y)),
         "postcomposition cannot recover erased distinction")

    p1 = lambda xyz: (xyz[0], xyz[1])
    p2 = lambda xy: xy[0]
    a, b = (2, 3, 4), (2, 3, 900)
    test("05 nested_projection_collapse", p2(p1(a)) == p2(p1(b)) and a != b,
         "composed projection retains earlier collapse")

    f = lambda x: x*x
    g = lambda y: y-4
    direct = {x for x in range(-3,4) if g(f(x)) == 0}
    staged = {x for x in range(-3,4) if f(x) in {y for y in range(0,10) if g(y) == 0}}
    test("06 zero_preimage_composition", direct == staged == {-2,2},
         "inverse-image composition identity holds")

    singular = lambda v: (v[0]+v[1], 2*(v[0]+v[1]))
    invertible = lambda v: (v[0]+v[1], v[1])
    v = (1,-1)
    test("07 singular_map_creates_kernel_zero", v != (0,0) and singular(v) == (0,0),
         "singular map can map nonzero input to zero")
    test("08 invertible_map_preserves_nonzero", invertible(v) != (0,0),
         "invertible map has trivial kernel")

    terms = (6,-6)
    test("09 cancellation_breaks_under_deletion", sum(terms) == 0 and sum(terms[:1]) != 0,
         "zero aggregate depends on complete contribution set")

    loop = [(0,0),(2,0),(0,0)]
    tail = [(0,0),(0,3)]
    disp_loop = (loop[-1][0]-loop[0][0], loop[-1][1]-loop[0][1])
    disp_tail = (tail[-1][0]-tail[0][0], tail[-1][1]-tail[0][1])
    test("10 path_concatenation_displacement", disp_loop == (0,0) and disp_tail == (0,3),
         "loop contributes zero net displacement but positive path length")

    q = lambda xy: xy[0]
    test("11 quotient_equivalence_class", q((7,0)) == q((7,8)) and (7,0) != (7,8),
         "quotient equality is weaker than source equality")

    d = lambda a,b: abs(a-b)
    h = lambda x: x+11
    test("12 isometry_preserves_metric_zero", d(3,3) == 0 and d(h(3),h(3)) == 0 and d(3,4) == d(h(3),h(4)),
         "isometry preserves distances and zero-distance identity")

    print(f"TOTAL: {passed}/12")
    print("RESULT: finite composition identities and counterexamples verified")
    print("LIMIT: no universal Ω operator or physical mechanism established")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
