# Reproduce the finite checks

Use Python 3 with [NumPy and SciPy](requirements.txt). From the repository root, run

```bash
python -m pip install -r verification/requirements.txt
OPENBLAS_NUM_THREADS=1 python verification/verify_front.py
OPENBLAS_NUM_THREADS=1 python verification/verify_apertures.py --lattice
```

The front check computes weighted continuum Hankel matrices at two quadrature sizes, checks the ordinary and fifth-order threshold estimates, and compares against the exact lattice propagator at several gaps. The ordinary kernel uses Bessel amplitudes on the lattice. The tuned and detuned amplitudes use a discrete Fourier transform of the exact dispersion. Large positive rescaled detuning recovers the cubic threshold after rescaling the length.

| Continuum front | Largest transmissivity at ballistic time | Scaled half-line crossing |
| --- | ---: | ---: |
| Cubic | 0.0305570126 | 1.8223431036 |
| Fifth order | 0.0530987760 | 1.8188832428 |

The aperture check computes the optimized square-aperture widths near 1.602442 and 1.919204 in the cubic and fifth-order models. It samples competing time lobes within the analytically bounded search windows. Omitting `--lattice` skips the direct lattice comparison, which uses rounded lattice widths and gaps up to 65,536.

The checks compare discretizations, normalization conventions and finite lattice values. Threshold constants are numerical estimates. The [front proof](../science/front.md), [detuning analysis](../science/dispersion.md), and [aperture theorem](../science/apertures.md) establish the asymptotic statements and their scope.
