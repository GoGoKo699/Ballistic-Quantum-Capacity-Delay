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

## Local dark-momentum loss

Run the additional check:

```bash
OPENBLAS_NUM_THREADS=1 python verification/verify_dark_loss.py
```

This computes quadrature for the analytic kernels at two spatial meshes, checks the coherent and dissipative endpoint values, and tests the crossover from both quadratic-loss mixtures towards the Gaussian. It compares the solved Poisson-amplitude chain on apertures nine Gaussian widths wide at gaps through 16,384, and uses the exact finite lattice Fourier propagator for the five loss/order design cases at gaps through 8,192. The finite-block matrices use the midpoint-aligned time coordinate; the one-site shift does not alter the leading asymptotic scale.

| Kernel at the indicated normalized width | Top transmissivity at ballistic time | Half-line crossing, numerical |
| --- | ---: | ---: |
| Cubic, lossless | 0.030557013 | 1.822343104 |
| Gaussian, quadratic-loss dominated | 0.078448032 | 2.072950121 |
| Mixed cubic and quadratic loss, equal scales | 0.051223981 | 2.385966143 |
| Quintic, lossless | 0.053098776 | 1.818883243 |
| Mixed quintic and quadratic loss, equal scales | 0.065114632 | 2.359215136 |
| Fourth-order loss dominated | 0.105465584 | 1.959445264 |

The exactly matched directional chain approaches the Gaussian crossing:

| Distance | Midpoint-aligned scaled crossing |
| ---: | ---: |
| 64 | 2.357471408 |
| 256 | 2.215059345 |
| 1,024 | 2.143966594 |
| 4,096 | 2.108448807 |
| 16,384 | 2.090697077 |

The largest absolute transmissivity discrepancy over the fifteen matched finite-FFT versus continuum comparisons at a specified scaled time was below 0.008. These are finite numerical comparison checks, not interval-certified crossing numbers or proofs of convergence. The analytic norm limit, all-time earliest-crossing argument, design-rule exponent and scope are in [the dark-loss theorem](../science/dark-loss.md).
