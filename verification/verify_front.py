#!/usr/bin/env python3
"""Reproduce front thresholds by contour quadrature and direct lattice evolution."""

from functools import lru_cache

import numpy as np
from scipy.linalg import eigvalsh
from scipy.optimize import brentq
from scipy.special import airy, jv, roots_legendre


@lru_cache(maxsize=None)
def gauss_legendre(count, right):
    nodes, weights = roots_legendre(count)
    return (nodes + 1.0) * right / 2.0, weights * right / 2.0


def generalized_airy(arguments, cubic, quintic):
    """Integrate the odd-polynomial Airy phase along Im(p) = 1."""
    if quintic == 0 and cubic == 1:
        return airy(arguments)[0]
    nodes, weights = gauss_legendre(128, 9.0)
    contour = nodes + 1j
    phase = cubic * contour**3 / 3.0 + quintic * contour**5 / 5.0
    values = np.exp(1j * (arguments[..., None] * contour + phase))
    return np.sum(values.real * weights, axis=-1) / np.pi


def transmissivity(matrix):
    last = matrix.shape[0] - 1
    smallest = eigvalsh(matrix, subset_by_index=[0, 0])[0]
    greatest = eigvalsh(matrix, subset_by_index=[last, last])[0]
    return float(max(smallest**2, greatest**2))


def continuum_transmissivity(s, cubic, quintic, count=90, width=22.0):
    points, weights = gauss_legendre(count, width)
    arguments = points[:, None] + points[None, :] - s
    kernel = generalized_airy(arguments, cubic, quintic)
    scales = np.sqrt(weights)
    return transmissivity(scales[:, None] * kernel * scales[None, :])


def continuum_crossing(cubic, quintic, count=90, width=22.0):
    return brentq(
        lambda s: continuum_transmissivity(s, cubic, quintic, count, width) - 0.5,
        0.0,
        5.0,
        xtol=2e-11,
    )


def detuned_dispersion(q, delta):
    # Momentum q is measured from pi/2, removing the carrier phase i**n.
    return (9.0 + delta) * np.sin(q) - np.sin(3.0 * q) / 3.0


def lattice_transmissivity(distance, s, order, beta=0.0, width=18.0):
    """Use the finite square block nearest the gap on the infinite lattice."""
    if order == 3:
        length = (distance / 2.0) ** (1.0 / 3.0)
        spacing = length
        displacement = distance + s * spacing
    elif order == 5:
        length = (3.0 * distance / 8.0) ** (1.0 / 5.0)
        spacing = length * max(1.0, beta ** (1.0 / 3.0))
        detuning_scale = 2.0 * beta * length**3
        delta = 8.0 * detuning_scale / (distance - detuning_scale)
        displacement = distance + s * spacing
        time = displacement / (8.0 + delta)
    else:
        raise ValueError("order must be 3 or 5")

    sites = int(np.ceil(width * spacing))
    max_distance = distance + 2 * sites - 2
    offsets = np.arange(distance, max_distance + 1)
    if order == 3:
        propagator = jv(offsets, displacement)
    else:
        # A Fourier grid far larger than the travel distance suppresses wraparound.
        grid_size = 1 << (8 * (max_distance + 1) - 1).bit_length()
        momenta = 2.0 * np.pi * np.arange(grid_size) / grid_size
        evolution = np.exp(-1j * time * detuned_dispersion(momenta, delta))
        coefficients = np.fft.ifft(evolution)[offsets]
        np.testing.assert_allclose(coefficients.imag, 0.0, atol=2e-10)
        propagator = coefficients.real

    indices = np.arange(sites)
    block = propagator[indices[:, None] + indices[None, :]]
    return transmissivity(block), spacing


def verify_continuum():
    known = (
        ("cubic", 1.0, 0.0, 0.030557012642, 1.822343103558),
        ("quintic", 0.0, 1.0, 0.053098775998, 1.818883242766),
    )
    for name, cubic, quintic, expected_eta, expected_crossing in known:
        for count, width in ((60, 18.0), (90, 22.0)):
            eta = continuum_transmissivity(0.0, cubic, quintic, count, width)
            crossing = continuum_crossing(cubic, quintic, count, width)
            np.testing.assert_allclose(eta, expected_eta, rtol=0.0, atol=2e-8)
            np.testing.assert_allclose(crossing, expected_crossing, rtol=0.0, atol=2e-7)
            print(f"{name:7} n={count:2} width={width:4.0f} "
                  f"eta(0)={eta:.10f} crossing={crossing:.10f}")


def verify_lattice_fronts():
    cases = (
        (3, 0.0, (64, 512, 4096), 1.0, 0.0),
        (5, 0.0, (128, 1024, 8192), 0.0, 1.0),
        (5, 0.75, (128, 1024, 8192), 0.75, 1.0),
        (5, 2.0, (128, 1024, 8192), 1.0, 2.0 ** (-5.0 / 3.0)),
    )
    for order, beta, distances, cubic, quintic in cases:
        expected = continuum_crossing(cubic, quintic)
        errors = []
        for distance in distances:
            crossing = brentq(
                lambda s: lattice_transmissivity(distance, s, order, beta)[0] - 0.5,
                0.0,
                5.0,
                xtol=1e-7,
            )
            eta_before, spacing = lattice_transmissivity(distance, 0.0, order, beta)
            assert eta_before < 0.5
            # Compare quadrature at cell centers. The raw s still uses the site gap.
            midpoint_crossing = crossing + 1.0 / spacing
            errors.append(abs(midpoint_crossing - expected))
            print(f"m={order} beta={beta:4.2f} L={distance:5} "
                  f"raw s={crossing:.7f} midpoint s={midpoint_crossing:.7f} "
                  f"continuum s={expected:.7f} eta(0)={eta_before:.7f}")
        assert errors[-1] < errors[0], (order, beta, errors)
        assert errors[-1] < 0.06, (order, beta, errors)


def verify_cubic_crossover():
    ordinary_crossing = continuum_crossing(1.0, 0.0)
    errors = []
    for beta in (1.0, 4.0, 16.0, 64.0):
        # Dilating x by beta**(1/3) fixes the cubic coefficient to one.
        crossing = continuum_crossing(1.0, beta ** (-5.0 / 3.0))
        errors.append(abs(crossing - ordinary_crossing))
        print(f"beta={beta:5.1f} s/beta**(1/3)={crossing:.9f} "
              f"cubic reference={ordinary_crossing:.9f}")
    assert errors[-1] < errors[0]
    assert errors[-1] < 0.002


if __name__ == "__main__":
    verify_continuum()
    verify_lattice_fronts()
    verify_cubic_crossover()
