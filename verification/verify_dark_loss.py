#!/usr/bin/env python3
"""Numerical continuum and exact/finite-lattice checks for the vacuum-loss front.

These are discretization/convergence checks, not interval certificates of roots.
The analytic first-time theorem is in science/dark-loss.md.
"""
from functools import lru_cache
import numpy as np
from scipy.linalg import eigvalsh
from scipy.optimize import brentq
from scipy.special import airy, roots_legendre
from scipy.stats import poisson


@lru_cache(maxsize=None)
def quadrature(count, width):
    p, w = roots_legendre(count)
    return (p + 1) * width / 2, w * width / 2


def power(matrix):
    n = matrix.shape[0] - 1
    lo = eigvalsh(matrix, subset_by_index=[0, 0])[0]
    hi = eigvalsh(matrix, subset_by_index=[n, n])[0]
    return float(max(lo * lo, hi * hi))


def kernel(z, m, r, alpha, beta, count=240):
    if alpha == 0 and r == 1:
        return np.exp(-z * z / 2) / np.sqrt(2 * np.pi)
    if alpha == 1 and beta == 0 and m == 3:
        return airy(z)[0]
    # The shifted integrand is conjugate-paired at ±Re(p).
    nodes, weights = quadrature(count, 10.0)
    p = nodes + 0.5j
    phase = 1j * alpha * p**m / m - beta * p**(2*r) / 2
    return np.sum(np.exp(1j*z[..., None]*p + phase).real * weights, axis=-1) / np.pi


def continuum(s, m, r, alpha, beta, count=70, width=22.0):
    x, w = quadrature(count, width)
    z = x[:, None] + x[None, :] - s
    return power(np.sqrt(w[:, None] * w[None, :]) * kernel(z, m, r, alpha, beta))


def crossing(m, r, alpha, beta, count=70, width=22.0):
    return brentq(lambda s: continuum(s, m, r, alpha, beta, count, width) - 0.5,
                  -2, 7, xtol=2e-10)


def normalized(m, r, b):
    # b = (d/ell)^(2r), so change to width max(ell,d).
    rho = max(1.0, b**(1/(2*r)))
    return rho, rho**(-m), b / rho**(2*r)


def check_kernels():
    cases = [
        (3, 1, 1., 0., 1.822343103558),
        (3, 1, 0., 1., 2.072950120765),
        (3, 1, 1., 1., 2.38596614258),
        (5, 1, 1., 0., 1.818883242766),
        (5, 1, 1., 1., None),
        (5, 2, 0., 1., None),
    ]
    for m, r, alpha, beta, expected in cases:
        x = crossing(m, r, alpha, beta, 60, 18.0)
        y = crossing(m, r, alpha, beta, 90, 22.0)
        np.testing.assert_allclose(x, y, atol=3e-7, rtol=0)
        if expected is not None:
            np.testing.assert_allclose(y, expected, atol=3e-7, rtol=0)
        at_zero = continuum(0., m, r, alpha, beta)
        assert at_zero < .5
        print(f"continuum m={m} r={r} alpha={alpha:.1f} beta={beta:.1f} "
              f"eta(0)={at_zero:.9f} crossing={y:.9f}")
    gaussian = crossing(3, 1, 0., 1.)
    for m in (3, 5):
        errors = []
        for b in (1., 4., 16., 64.):
            rho, a, k = normalized(m, 1, b)
            s = crossing(m, 1, a, k)
            errors.append(abs(s-gaussian))
            print(f"mixed m={m} b={b:4.0f} w/ell={rho:.2f} crossing_w={s:.9f}")
        assert errors[-1] < errors[0]
        assert errors[-1] < 2e-3


def check_poisson():
    # v*=kappa=1, r=1, exact n-th Fourier amplitude is Poisson(t;n).
    g = 4096
    q = 2 * np.pi * np.arange(g) / g
    t = 32.7
    amplitudes = np.fft.ifft(np.exp((-1j*np.sin(q) - (1-np.cos(q)))*t))
    np.testing.assert_allclose(amplitudes[:150], poisson.pmf(np.arange(150),t),
                               rtol=0, atol=2e-13)
    np.testing.assert_allclose(amplitudes[-150:], 0, atol=2e-13)
    s_g = crossing(3, 1, 0., 1.)
    errs = []
    for L in (64, 256, 1024, 4096, 16384):
        w = np.sqrt(L)
        n = int(np.ceil(9*w))
        i = np.arange(n)
        def eta(s, width=n):
            # The -1 translates the lattice samples to quadrature cell centers.
            t = L+s*w-1
            a = poisson.pmf(np.arange(L, L+2*width-1), t)
            ix = i[:width]
            return power(a[ix[:, None]+ix[None, :]])
        s = brentq(lambda s: eta(s)-.5, 0, 5, xtol=5e-8)
        # The exact matrix is truncated to a large finite aperture.
        errs.append(abs(s-s_g))
        print(f"Poisson L={L:5d} sites={n:4d} eta(0)={eta(0):.9f} "
              f"midpoint_crossing={s:.9f}")
    assert np.all(np.diff(errs) < 0)
    assert errs[-1] < 0.02


def lattice_parameters(L, m, r, kappa):
    ell=(L/2)**(1/3) if m == 3 else (3*L/8)**(1/5)
    d=(kappa*L)**(1/(2*r))
    w=max(ell,d)
    return w, (ell/w)**m, (d/w)**(2*r)


def check_lattice():
    # v*=1, tuned B=1/8. Compare finite-L near-front transfer values to the
    # limiting kernel evaluated at the matched coefficients and rounded widths.
    for m, r, kappa in ((3, 1, .2), (5, 1, .1), (5, 2, .5),
                        (3, 2, .5), (5, 3, .5)):
        errs=[]
        for L in (512, 2048, 8192):
            w, alpha, beta=lattice_parameters(L,m,r,kappa)
            n=int(np.ceil(10*w))
            max_n=L+2*n-2
            gsize=1 << (8*(max_n+1)-1).bit_length()
            q=2*np.pi*np.arange(gsize)/gsize
            E=np.sin(q) if m==3 else (9*np.sin(q)-np.sin(3*q)/3)/8
            loss=(2-2*np.cos(q))**r*kappa/2
            s=2.2
            t=L+s*w-1
            coefficients=np.fft.ifft(np.exp((-1j*E-loss)*t))[L:max_n+1]
            np.testing.assert_allclose(coefficients.imag,0,atol=2e-10)
            i=np.arange(n)
            eta=power(coefficients.real[i[:,None]+i[None,:]])
            target=continuum(s,m,r,alpha,beta,width=n/w)
            err=abs(eta-target)
            errs.append(err)
            print(f"FFT m={m} r={r} L={L:5d} alpha={alpha:.5f} beta={beta:.5f} "
                  f"eta={eta:.8f} continuum={target:.8f} error={err:.3g}")
        # Accidental cancellation can make a small-L discrepancy unusually small.
        # Use bounded finite comparisons, not a false monotone-convergence test.
        assert max(errs) < .045
        assert errs[-1] < .035


if __name__ == "__main__":
    check_kernels()
    check_poisson()
    check_lattice()
    print("PASS: bounded quadrature, exact-Poisson and finite FFT checks")
