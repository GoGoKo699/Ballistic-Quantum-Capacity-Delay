# Finite endpoint apertures

Let the sender occupy $`j=0,-1,\ldots,-(A-1)`$ and the receiver occupy $`j=L,\ldots,L+B-1`$. The [lattice transfer matrix](front.md) has entries $`U_{L+i+j}(t)`$, with $`0\le i\lt B`$ and $`0\le j\lt A`$. Take $`A/\ell\to a`$, $`B/\ell\to b`$, and $`t=(L+s\ell)/v_*`$. The front limit is the integral operator

```math
(H_s^{a,b} f)(x)=\int_0^a \mathrm{Ai}_m(x+y-s)f(y)\,dy,
\qquad x\in[0,b],\qquad m\in\{3,5\}.
```

Here $`\mathrm{Ai}_3=\mathrm{Ai}`$ and $`\mathrm{Ai}_5=F_0`$ in the [dispersion notation](dispersion.md).

Write $`\eta_{a,b}(s)=\|H_s^{a,b}\|^2`$. The endpoint channel has positive unassisted quantum capacity at any fixed $`s`$ with $`\eta_{a,b}(s)>1/2`$, for sufficiently large $`L`$. For $`\eta_{a,b}(s)\lt 1/2`$, its capacity is zero for sufficiently large $`L`$. Both conclusions follow from the pure-loss decomposition and operator-norm convergence of the lattice matrix.

## The support scale is necessary at both endpoints

In a bounded front window, let $`G_N`$ be the geometric sum with $`N`$ terms.

```math
G_N=\sum_{k=0}^{N-1}e^{-2k/\ell}.
```

The sum can extend to infinity. The shifted-contour estimate gives

```math
\sum_{i=0}^{B-1}\sum_{j=0}^{A-1} |U_{L+i+j}(t)|^2
\le C\ell^{-2}e^{2s} G_A G_B .
```

Since each sum is bounded by either its term count or the infinite sum,

```math
G_N\le C_0\ell\min(N/\ell,1).
```

Hence an $`o(\ell)`$ aperture at either endpoint forces all transmissivities to zero uniformly in a bounded front window, including when the other endpoint is a half-line. This gives a support requirement for every encoding and decoding in the model. For finite apertures above threshold, the leading singular modes give explicit passive sender and receiver mode matching.

With one scaled half-line, any positive fixed width at the other endpoint eventually suffices within the scaled model. For example, for a unit vector $`f`$ supported on $`[0,a]`$, the full-line Airy transform $`U_0`$ is unitary and $`U_sf(x)=U_0f(x-s)`$. Hence

```math
\|H_s^{a,\infty}f\|^2=\int_{-s}^\infty |U_0 f(u)|^2\,du\longrightarrow 1
\qquad(s\to+\infty).
```

Reciprocity follows by taking the adjoint. The required scaled delay can depend on the finite width.

## Critical square aperture

For $`0\lt a,b\lt \infty`$, put

```math
F_m(a,b)=\max_{s\in\mathbb R}\eta_{a,b}(s).
```

The maximum is attained. The Airy kernel is continuous and bounded, and it tends to zero at both ends of the real line. The positive-argument tail follows from the vertical contour shift. For $`z\lt 0`$, rescaling $`u=|z|^{1/(m-1)}q`$ in the oscillatory integral reduces it to a phase with two nondegenerate stationary points at $`q=\pm1`$. Stationary phase near them and integration by parts elsewhere give $`\mathrm{Ai}_m(z)=O(|z|^{-(m-2)/(2(m-1))})`$. Thus the Hilbert–Schmidt norm of a fixed finite rectangle tends to zero as $`|s|\to\infty`$. Continuity in $`s`$ then gives an attained maximum.

Regard all finite rectangles as compressions on a common half-line space, with zero extension. Changing the aperture widths changes the operator norm by at most the supremum of the kernel times the square root of the area of the symmetric difference of the rectangles. This is uniform in $`s`$, so $`F_m`$ is continuous. Increasing either aperture strictly increases $`F_m`$. To see this for the receiver width, fix a maximizing $`s`$ for the smaller rectangle and an extremizing input of norm one. Its full response is entire in the receiver coordinate by contour integration and compact input support. The response has strictly positive norm on the original receiver interval, so it has strictly positive norm on each newly included interval by analyticity. The sender argument follows by taking the adjoint. The same reasoning with the full-line unitary shows $`\eta_{a,b}(s)\lt 1`$ at each finite rectangle and finite $`s`$.

The area bound $`F_m(a,b)\le ab\sup_{z\in\mathbb R}|\mathrm{Ai}_m(z)|^2`$ gives $`F_m(a,a)\to0`$ as $`a\downarrow0`$. At fixed $`s`$, increasing both apertures to infinity recovers the half-line operator in Hilbert–Schmidt norm. The half-line norms tend to one as $`s\to+\infty`$, so $`F_m(a,a)\to1`$ as $`a\to\infty`$. There is consequently a unique critical square width $`a_m^{\rm c}`$ with

```math
F_m(a_m^{\rm c},a_m^{\rm c})=\tfrac12.
```

A square of scaled width $`a>a_m^{\rm c}`$ has an open interval of scaled times with positive capacity. A square of width $`a\lt a_m^{\rm c}`$ has zero capacity throughout the limiting front. At equality the peak limiting transmissivity is exactly one half, and finite-$`L`$ corrections can settle the status of a particular lattice aperture. The same argument gives a unique critical sender width for each positive finite receiver width, since the limits of $`F_m(a,b)`$ as the sender width ranges from zero to infinity are zero and one.

## From the front to all propagation times in two lattices

For nearest-neighbor hopping and for the tuned first-/third-neighbor hopping, the front also determines the peak over all times for apertures proportional to $`\ell`$. The group velocity in each example is strictly monotone between its minimum and maximum on each half-period. For the tuned model this follows from

```math
v(k)=4b_0\bigl(3\sin k-\sin^3 k\bigr)
```

with $`b_0>0`$ denoting the parameter in $`\epsilon(k)=-9b_0\cos k-(b_0/3)\cos3k`$.

For $`n=L+i+j`$, consider times after the front and put $`\delta=v_*-n/t>0`$. When $`\delta`$ is small there are two saddles, at distances of order $`\delta^{1/(m-1)}`$ from the velocity maximum. In neighborhoods of fixed relative radius around the saddles, the second derivative of the phase divided by $`t`$ has absolute value bounded below by a constant times $`\delta^{(m-2)/(m-1)}`$. The second-derivative oscillatory integral estimate bounds their contribution by $`C t^{-1/2}\delta^{-(m-2)/(2(m-1))}`$. On the complementary monotone intervals, the first derivative divided by $`t`$ has absolute value at least $`c\delta`$, giving $`C/(t\delta)`$. At speed deficits bounded below, the saddles for $`n/t\in[0,v_*-\delta_0]`$ are uniformly nondegenerate and $`|U_n(t)|\le Ct^{-1/2}`$.

In the small-deficit case $`t\asymp L`$. With $`u=(v_*t-n)/\ell`$ and $`\nu=(m-2)/(2(m-1))`$, the estimate reads $`\ell |U_n(t)|\le C(u^{-\nu}+u^{-1})`$. In the fixed-deficit case $`\ell |U_n(t)|\le C\ell L^{-1/2}`$. If $`A,B=O(\ell)`$, then $`u\ge s-(A+B)/\ell`$ and the matrix norm is at most $`\sqrt{AB}\max_{i,j}|U_{L+i+j}(t)|`$. This bounds the entire late tail uniformly. The prefront contour estimate controls the early tail. Together with uniform convergence on compact front windows this proves

```math
\lim_{L\to\infty}\sup_{t\ge0}\|P_R e^{-iht}P_S\|^2=F_m(a,b)
```

for the two dispersions above and finite positive $`a,b`$. In particular, a fixed scaled square width below critical has zero capacity at all times for sufficiently large gaps in those examples. For a general finite-range dispersion, the finite-aperture statement applies around the fastest front. Other velocity extrema can generate later fronts.

## Numerical checks

Run `python verification/verify_apertures.py` to reproduce the continuum widths, peak coordinates, and comparison across sampled time lobes. Add `--lattice` to check the rounded apertures on the two exact dispersions at gaps up to 65,536.

The table uses Gauss–Legendre quadrature for the weighted square Hankel matrix and maximizes the absolute eigenvalue squared over $`s`$. The $`m=3`$ kernel was obtained from the Airy function. For $`m=5`$ the kernel was obtained from the shifted contour with shifts ranging from $`0.25`$ to $`0.35`$. Comparing $`24,36,52`$ aperture nodes, $`180,240,280`$ contour nodes, and multiple time lobes gave the following estimates.

| Phase degree | Critical aperture $`a_m^{\rm c}`$ | Peak coordinate at criticality |
| ---: | ---: | ---: |
| 3 | 1.602442 | 2.417828 |
| 5 | 1.919204 | 2.455424 |

The far tails can be excluded for widths near these estimates. For $`z=-a\lt 0`$, split the half-line oscillatory integral around $`R=a^{1/(m-1)}`$ with radius $`r=cR^{-(m-2)/2}`$. The central integral is bounded by $`2r`$. Each outer interval has monotone phase derivative and contributes at most twice the reciprocal of its minimum absolute phase derivative. With $`c=1.1`$ for $`m=3`$ and $`c=0.8`$ for $`m=5`$, this gives $`|\mathrm{Ai}_3(-a)|\le1.38a^{-1/4}`$ for $`a\ge120`$ and $`|\mathrm{Ai}_5(-a)|\le a^{-3/8}`$ for $`a\ge17`$. The area bound then places the transmissivity below one half for square widths at most $`1.61`$ when $`s\ge128`$ and at most $`1.93`$ when $`s\ge21`$, respectively. The shifted-contour exponential bound gives the same exclusion for $`s\le-4`$. The reported numbers are converged quadrature estimates over the remaining ranges, with finite-time sampling and optimization inside those ranges.

As a direct lattice check, choose $`v_*=1`$, round the aperture size to $`A=B=\mathrm{round}(a_m^{\rm c}\ell)`$, and compare at $`t=L+s\ell-1`$ with the continuum square of width $`A/\ell`$ at the quoted peak $`s`$. The one-site shift aligns the lattice sample with the midpoint of each quadrature cell. The ordinary lattice amplitudes were computed by Bessel evaluation and the tuned amplitudes by the discrete Fourier rule applied to the exact propagator.

| Phase degree | Gap $`L`$ | Aperture sites per endpoint | Lattice peak-coordinate transmissivity | Continuum at the same scaled aperture |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 256 | 8 | 0.488435 | 0.493800 |
| 3 | 4,096 | 20 | 0.487662 | 0.488570 |
| 3 | 65,536 | 51 | 0.496276 | 0.496429 |
| 5 | 256 | 5 | 0.544523 | 0.528852 |
| 5 | 4,096 | 8 | 0.478620 | 0.473132 |
| 5 | 65,536 | 14 | 0.478477 | 0.476617 |
