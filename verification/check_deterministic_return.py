"""Exact polynomial and Choi checks plus a small-allocation numerical evaluator."""

import argparse
from decimal import Decimal, localcontext
from math import comb, prod

import numpy as np
import sympy as sp
from scipy.optimize import minimize

from verify_all_allocation import dim_h, orbit_weights

t = sp.Symbol("t")


def jacobi(d, r, j):
    return sp.Poly(sp.jacobi(j, d-2, r, 2*t-1) / comb(j+d-2, j), t)


def weights(d, n, m):
    """Compute every product weight by exact leading-term elimination."""
    n, m = max(n, m), min(n, m)
    if d < 2 or m < 1:
        raise ValueError("need d >= 2 and n,m >= 1")
    basis = [jacobi(d, n-m, j) for j in range(n+2*m+1)]
    q = sp.Poly(t**(m-1)*(1+t)/2, t)
    matrix = sp.zeros(len(basis), n+m+1)
    for ell in range(n+m+1):
        poly = q * jacobi(d, 0, ell)
        for j in range(poly.degree(), -1, -1):
            coeff = poly.nth(j) / basis[j].LC()
            matrix[j, ell] = coeff
            poly -= basis[j] * coeff
        assert poly.is_zero and sum(matrix[:, ell]) == 1
    assert min(matrix) >= 0
    # The endpoint can exceed 2m when the ordinary pool is larger.
    assert matrix[m, n+m] > 0
    p = sp.Matrix(orbit_weights(d, n, m))
    assert sum(p) == 1
    return p, matrix


def numerical_interval(p, matrix):
    """Report a feasible value and a tangent upper estimate, both floating point."""
    a = np.array(matrix[:len(p), :], dtype=float)
    p = np.array(p, dtype=float).ravel()
    k = a.shape[1]

    def amplitude(x):
        return np.sqrt(p * (a @ x)).sum()

    def gradient(x):
        return 0.5 * a.T @ np.sqrt(p / np.maximum(a @ x, 1e-100))

    result = minimize(lambda x: -amplitude(x), np.full(k, 1/k),
                      jac=lambda x: -gradient(x), method="SLSQP",
                      bounds=[(0, 1)]*k,
                      constraints={"type": "eq", "fun": lambda x: x.sum()-1,
                                   "jac": lambda x: np.ones(k)},
                      options={"ftol": 1e-14, "maxiter": 500})
    if not result.success:
        raise RuntimeError(result.message)
    x = result.x.clip(min=0)
    x /= x.sum()
    g = gradient(x)
    lo = amplitude(x)
    hi = lo + g.max() - g @ x
    return lo**2, hi**2


def qubit_choi():
    """Direct Haar average on a qubit, independent of the Jacobi calculation."""
    # t is uniform on [0,1]. The off-diagonal z has uniform phase and
    # squared magnitude t(1-t). Average the Laurent constant term over t.
    z = sp.Symbol("z")

    def average(expr):
        poly = sp.Poly(sp.expand(expr).coeff(z, 0), t)
        return sum(c / (j+1) for (j,), c in poly.terms())

    def outer(a, b):
        return (a*b.T.subs(z, t*(1-t)/z)).applyfunc(average)

    v = sp.Matrix([t, z, t*(1-t)/z, 1-t])
    identity = sp.Matrix([1, 0, 0, 1])
    p0 = identity*identity.T/2
    p1 = sp.eye(4)-p0
    target = sp.Matrix([1, *v])/sp.sqrt(2)
    env = (sp.sqrt(sp.Rational(45, 112))*identity
           + sp.sqrt(sp.Rational(11, 28))*(v-identity/2))
    w = sp.kronecker_product(v.subs(z, t*(1-t)/z), target)
    h = outer(w, w)
    dual = 13*p0/24 + 13*p1/96
    slack = sp.kronecker_product(dual, sp.eye(5)) - h
    assert min(slack.eigenvals()) == 0
    cross = outer(sp.kronecker_product(target, env), v)
    iso = sp.sqrt(sp.Rational(42, 13))*cross*(p0+4*p1)
    assert sp.simplify(iso.T*iso) == sp.eye(4)
    choi = sum((k.vec()*k.vec().T for k in (iso[i::4, :] for i in range(4))),
               sp.zeros(20))
    assert sp.simplify(slack*choi) == sp.zeros(20)
    assert sp.simplify((h*choi).trace()) == dual.trace() == sp.Rational(91, 96)


def beta(d, k, j):
    return prod(sp.Rational(k-i, k+d+i) for i in range(j))


def monotonicity(d):
    """Compute the weighted integral directly, including the moving cutoff."""
    a = d-1

    def integral(poly):
        return sum(c/(i+1) for (i,), c in poly.terms())

    g = sp.Poly((1+t)/2, t)
    for ell in range(12):
        f = jacobi(d, 0, ell)
        previous = -1
        for k in range(14):
            mu = sp.Poly(t**k * (1-t)**(a-1), t)
            raw = integral(mu*(1-f))/integral(mu*(1-t))
            assert raw == sp.Rational(k+d, a)*(1-beta(d, k, ell))
            ratio = integral(mu*g*(1-f))/integral(mu*g*(1-t))
            assert ratio >= previous
            previous = ratio


def balanced(d, n):
    """Constructive overlap bounds using 45 decimal digits and an E5 recurrence."""
    def law(k):
        h = Decimal(1)/comb(k+d-1, d-1)
        values = [h]
        for j in range(k):
            h = h*(k-j)/(k+d+j)
            values.append(h*dim_h(d, 0, j+1))
        assert abs(sum(values)-1) < Decimal("1e-35")
        return values

    with localcontext() as ctx:
        ctx.prec = 45
        pm, p, pp = law(n-1)+[Decimal(0)], law(n), law(n+1)
        polar = sum((x*(x+y)/2).sqrt() for x, y in zip(p, pm))
        bound = sum((x*(y+2*x+z)/4).sqrt() for x, y, z in zip(p, pm, pp))
        assert 0 < polar < bound < 1
        return (1-bound**2)*32*n**4/(d*(d-1))


def self_test():
    p, a = weights(2, 1, 1)
    x = sp.Matrix([45, 11, 0])/56
    b = a*x
    assert sp.simplify(sum(sp.sqrt(pi*bi) for pi, bi in zip(p, b))**2) == sp.Rational(91, 96)
    qubit_choi()
    print("PASS: exact qubit sector value and independent Choi certificate 91/96")
    for case in [(2, 1, 1), (2, 2, 2), (3, 4, 1), (3, 2, 4), (5, 3, 3)]:
        p, a = weights(*case)
        lo, hi = numerical_interval(p, a)
        assert -1e-12 < hi-lo < 2e-6
        if case == (2, 1, 1):
            assert lo-1e-10 <= 91/96 <= hi+1e-10
        print(f"d,n,m={case}   numerical fidelity bounds {lo:.10f} .. {hi:.10f}")
    for d in (2, 3, 7):
        monotonicity(d)
        ratios = [balanced(d, n) for n in (50, 200, 1000)]
        assert abs(ratios[-1]-1) < Decimal("0.003")
        print(f"d={d}   scaled constructive errors", *(f"{x:.7f}" for x in ratios))
    print("PASS: exact product weights, finite monotonicity and balanced checks")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", nargs=3, type=int, metavar=("D", "N", "M"))
    args = parser.parse_args()
    if args.case is None:
        self_test()
    else:
        print("Floating-point fidelity bounds:", *numerical_interval(*weights(*args.case)))
