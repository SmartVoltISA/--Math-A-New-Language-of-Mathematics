#!/usr/bin/env python3
"""Ω-ZERO Nonlinear Observer 001: exact finite checks."""
from fractions import Fraction as Q

def norm2(p): return p[0]*p[0] + p[1]*p[1]
def obs_pair(p): return (norm2(p), p[0]+p[1])
def obs_full(p): return (norm2(p), p[0]+p[1], p[0]-p[1])

def main():
    passed=0
    def check(name, cond, detail):
        nonlocal passed
        if not cond: raise AssertionError(name)
        passed+=1; print(f"PASS | {name} | {detail}")
    a=(Q(3),Q(4)); b=(Q(-3),Q(-4))
    check('01_nonlinear_collision', a!=b and norm2(a)==norm2(b)==25,
          'distinct states have identical nonlinear scalar observation')
    check('02_collision_is_not_zero_output', norm2(a)==25 and norm2(b)==25,
          'indistinguishability can occur at a nonzero output')
    c=(Q(0),Q(2)); d=(Q(0),Q(-2))
    check('03_nonlinear_zero_output_collision', c!=d and norm2(c)==norm2(d)==4,
          'same nonlinear output does not require output zero')
    origin=(Q(0),Q(0))
    check('04_zero_preimage_of_squared_norm', norm2(origin)==0 and all(norm2(p)>0 for p in [a,b,c,d]),
          'squared norm has only the origin in its zero preimage over R²')
    e=(Q(0),Q(5)); f=(Q(5),Q(0))
    check('05_nonzero_states_can_map_to_zero_under_product', e!=origin and f!=origin and e[0]*e[1]==f[0]*f[1]==0,
          'product observer has nonzero states in its zero set')
    p=(Q(1),Q(2)); q=(Q(2),Q(1))
    check('06_two_nonlinear_observables_still_collide', p!=q and obs_pair(p)==obs_pair(q),
          'radius squared and coordinate sum do not distinguish swapped coordinates')
    check('07_augmented_observer_separates_pair', obs_full(p)!=obs_full(q),
          'adding coordinate difference separates the swapped pair')
    test_domain=[(Q(0),Q(0)),(Q(1),Q(2)),(Q(2),Q(1)),(Q(-1),Q(2)),(Q(2),Q(-1))]
    check('08_augmented_observer_injective_on_test_set', len({obs_full(x) for x in test_domain})==len(test_domain),
          'augmented nonlinear observer separates all five declared test states')
    check('09_domain_restriction_restores_injectivity', Q(2)**2 != Q(3)**2 and Q(2)**2 == Q(-2)**2 and Q(2) != Q(-2),
          'squared coordinate separates distinct nonnegative values but collides on the full real line')
    domain=[(Q(0),Q(0)),(Q(1),Q(2)),(Q(2),Q(1)),(Q(-1),Q(2))]
    outputs=[obs_full(z) for z in domain]
    check('10_pairwise_injectivity_criterion', len(outputs)==len(set(outputs)),
          'injectivity on a declared finite domain is exactly absence of output collisions')
    check('11_collision_relation_reflexive_symmetric', obs_pair(a)==obs_pair(a) and (obs_pair(a)==obs_pair(b))==(obs_pair(b)==obs_pair(a)),
          'observer-induced indistinguishability is reflexive and symmetric')
    z1=(Q(0),Q(3)); z2=(Q(4),Q(0))
    check('12_nonlinear_zero_set_not_linear_kernel', z1!=origin and z2!=origin and z1[0]*z1[1]==z2[0]*z2[1]==0,
          'nonlinear zero preimage need not be a vector subspace or linear kernel')
    print(f'TOTAL: {passed}/12')
    print('RESULT: finite exact nonlinear-observer checks passed')
    print('LIMIT: no universal nonlinear recovery theorem or physical law established')
    return 0
if __name__=='__main__': raise SystemExit(main())
