#!/usr/bin/env python3
"""Check the finite square aperture thresholds and optional lattice values."""

import argparse
import math
from functools import partial

import numpy as np
from scipy.optimize import brentq, minimize_scalar

from verify_front import continuum_transmissivity, lattice_transmissivity


def local_peak(eta, width, interval, count):
    fit = minimize_scalar(
        lambda s: -eta(s, count=count, width=width),
        bounds=interval,
        method="bounded",
        options={"xatol": 1e-7},
    )
    assert fit.success
    return -fit.fun, fit.x


def scan_peaks(eta, width, last_s):
    """Locate and refine sampled maxima over the finite time search interval."""
    grid = np.arange(-4.0, last_s + 0.125, 0.125)
    values = np.array([eta(s, count=24, width=width) for s in grid])
    peaks = [(values[0], grid[0]), (values[-1], grid[-1])]
    for index in range(1, len(grid) - 1):
        if values[index] >= max(values[index - 1], values[index + 1]):
            interval = (grid[index - 1], grid[index + 1])
            peaks.append(local_peak(eta, width, interval, count=24))
    return sorted(peaks, reverse=True)


def verify_apertures():
    # The tail bounds in science/apertures.md exclude the rest of the real line.
    cases = (
        (3, 1.0, 0.0, 128.0, (1.59, 1.61), 1.602442223, 2.41782833),
        (5, 0.0, 1.0, 21.0, (1.90, 1.93), 1.919203668, 2.45542378),
    )
    thresholds = {}
    for order, cubic, quintic, last_s, widths, expected_width, expected_s in cases:
        eta = partial(continuum_transmissivity, cubic=cubic, quintic=quintic)
        width = brentq(
            lambda a: local_peak(eta, a, (2.0, 3.0), count=24)[0] - 0.5,
            *widths,
            xtol=1e-9,
        )
        peak, s = local_peak(eta, width, (2.0, 3.0), count=52)
        scan = scan_peaks(eta, width, last_s)
        np.testing.assert_allclose(
            (width, s, peak), (expected_width, expected_s, 0.5),
            rtol=0.0, atol=2e-6,
        )
        np.testing.assert_allclose(scan[0], (peak, s), rtol=0.0, atol=2e-6)
        assert scan[1][0] < 0.2
        print(
            f"m={order} a_c={width:.9f} peak s={s:.9f} eta={peak:.9f} "
            f"next sampled lobe eta={scan[1][0]:.9f}"
        )
        thresholds[order] = (width, s, eta)
    return thresholds


def verify_lattices(thresholds):
    for order, (width, s, eta) in thresholds.items():
        errors = []
        for distance in (256, 4096, 65536):
            spacing = (
                (distance / 2) ** (1 / 3) if order == 3
                else (3 * distance / 8) ** (1 / 5)
            )
            sites = round(width * spacing)
            # The shared helper rounds width * spacing upward.
            helper_width = (sites - 0.5) / spacing
            value, observed_spacing = lattice_transmissivity(
                distance, s - 1 / spacing, order, width=helper_width,
            )
            assert math.isclose(spacing, observed_spacing)
            expected = eta(s, count=36, width=sites / spacing)
            errors.append(abs(value - expected))
            print(
                f"m={order} L={distance:5d} sites={sites:2d} "
                f"lattice={value:.9f} continuum={expected:.9f}"
            )
        assert errors[2] < errors[1] < errors[0]
        assert errors[-1] < 0.002


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--lattice", action="store_true",
        help="also check rounded apertures on lattices with gaps up to 65,536",
    )
    args = parser.parse_args()
    thresholds = verify_apertures()
    if args.lattice:
        verify_lattices(thresholds)


if __name__ == "__main__":
    main()
