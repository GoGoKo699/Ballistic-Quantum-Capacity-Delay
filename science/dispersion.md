# Dispersion engineering and detuning

The fastest group velocity sets the leading arrival time. The order of its maximum sets the additional time and endpoint width needed for positive unassisted quantum capacity. This section gives an explicit reciprocal lattice that changes both scales and quantifies the tuning needed to retain the improvement. The [channel model](channel.md) identifies transmissivity with the squared singular spectrum of the accessible propagator. The [ordinary front](front.md) and [finite endpoint widths](apertures.md) give its cubic counterparts.

## A reciprocal design with a flatter velocity maximum

Let $`B>0`$ be fixed and let $`\delta\geq0`$ denote a known static detuning of the nearest-neighbor hopping coefficient. Use the dispersion

```math
\epsilon_\delta(k)=-(9B+\delta)\cos k-\frac{B}{3}\cos(3k).
```

The first- and third-neighbor hopping magnitudes are $`(9B+\delta)/2`$ and $`B/6`$. At zero detuning their ratio is $`27`$. Write $`k=\pi/2+q`$ and $`u=\cos q`$. Then

```math
v(q)=\epsilon_\delta'(\pi/2+q)=(12B+\delta)u-4Bu^3,
\qquad v_*=8B+\delta,
```

and the exact velocity deficit is

```math
v_*-v(q)=\delta(1-u)+4B(1-u)^2(u+2).
```

Thus $`q=0`$ is the unique fastest right-moving momentum modulo $`2\pi`$. At $`\delta=0`$, the deficit begins at $`3Bq^4`$. Every fixed $`\delta>0`$ adds a quadratic deficit $`\delta q^2/2`$. The fastest velocity can be matched to that of a nearest-neighbor lattice by choosing $`8B`$ equal to its fastest velocity. The construction uses an additional third-neighbor hopping term, so this comparison fixes the speed and allows a larger interaction range.

## The capacity crossover

Let $`L`$ be the distance between the closest sender and receiver sites. Allow a detuning sequence $`\delta_L\geq0`$, and use the actual fastest speed $`v_{*,L}=8B+\delta_L`$ for that sequence. Define

```math
t_0=\frac{L}{v_{*,L}},\qquad
\ell_5=(3Bt_0)^{1/5},\qquad
\beta_L=\frac{\delta_Lt_0}{2\ell_5^3},\qquad
\ell_3=\left(\frac{\delta_Lt_0}{2}\right)^{1/3}.
```

For $`\beta\geq0`$ define the real function $`F_\beta`$ by the integral on any fixed horizontal contour above the real axis,

```math
F_\beta(x)=\frac{1}{2\pi}\int_{\mathbb R+ia}
\exp\!\left[i\left(xz+\frac{z^5}{5}+\frac{\beta z^3}{3}\right)\right]dz,
\qquad a>0.
```

The integral is independent of $`a`$ and is absolutely convergent on each such contour. Denote the operator on the two rescaled half-lines with kernel $`F_\beta(x+y-s)`$ by $`H_{\beta,s}`$. Its sharp capacity threshold $`s_\beta`$ is the unique solution of $`\|H_{\beta,s}\|^2=1/2`$. Define $`s_{\mathrm{Ai}}`$ by the same condition for the ordinary Airy kernel in place of $`F_\beta`$.

| Detuning regime as $`L\to\infty`$ | Length scale | First time of positive capacity, as an infimum |
| --- | --- | --- |
| $`\beta_L\to\beta\lt \infty`$ | $`\ell_5`$ | $`t_0+(s_\beta+o(1))\ell_5/v_{*,L}`$ |
| $`\beta_L\to\infty`$ | $`\ell_3`$ | $`t_0+(s_{\mathrm{Ai}}+o(1))\ell_3/v_{*,L}`$ |

The numerical endpoint values are $`s_0\approx1.81888324`$ and $`s_{\mathrm{Ai}}\approx1.82234310`$. At zero detuning $`\ell_5=(3L/8)^{1/5}`$. At any fixed positive detuning, $`\ell_3=\Theta(L^{1/3})`$. The fifth-order scale persists for $`\delta_L/B=O(L^{-2/5})`$, and the undetuned kernel itself requires $`\delta_L/B=o(L^{-2/5})`$. Indeed, in the bounded-$`\beta_L`$ regime one has

```math
\beta_L=\frac{1+o(1)}{16}\left(\frac83\right)^{3/5}
\frac{\delta_L}{B}L^{2/5}.
```

The infinite-$`\beta_L`$ statement is a simultaneous lattice limit, including detunings that vanish more slowly than $`L^{-2/5}`$. The continuum interpolation also connects the two limits through $`s_\beta/\beta^{1/3}\to s_{\mathrm{Ai}}`$ as $`\beta\to\infty`$.

For finite sender and receiver blocks whose widths divided by the relevant $`\ell_5`$ or $`\ell_3`$ approach $`a_S,a_R\in[0,\infty]`$, the limiting kernel is restricted to $`[0,a_R]\times[0,a_S]`$. If either width is smaller than the corresponding scale by a vanishing factor, the largest transmissivity tends to zero for any bounded rescaled delay, even with a half-line at the other end. For any fixed delay strictly above the half-line threshold, finite rescaled widths suffice because the omitted kernel tails tend to zero as the widths grow. The widths describe spatial access and the time counts free propagation between the input and output interfaces. A local device that must load or unload those modes through a separate control sequence would add its own preparation and readout times.

## Uniform lattice limit

Separate the carrier at $`k=\pi/2`$ and write $`E(q)=\epsilon_\delta(\pi/2+q)`$. The one-particle amplitude at displacement $`d`$ is

```math
U_d(t)=e^{i\pi d/2}\frac{1}{2\pi}\int_{-\pi}^{\pi}
e^{i(dq-tE(q))}\,dq.
```

The carrier is a product of sender and receiver diagonal phases on the block $`d=L+i+j`$. These phases preserve singular values. For real $`q\in[-\pi,\pi]`$ and $`0\lt \kappa\le1`$, the exact deficit gives the bound

```math
\mathrm{Im}\,E(q+i\kappa)\le
\kappa v_*-c\kappa(\delta q^2+Bq^4)+C(\delta\kappa^3+B\kappa^5),
```

with constants independent of $`B`$ and $`\delta`$. To see this, expand the two hyperbolic sine factors in

```math
\mathrm{Im}\,E(q+i\kappa)
=(9B+\delta)\cos q\sinh\kappa-\frac B3\cos(3q)\sinh(3\kappa).
```

The linear term is $`\kappa v(q)`$. The cubic correction is bounded above by $`C\kappa^3(\delta+Bq^2)`$ because $`\cos q-\cos(3q)=O(q^2)`$. The higher terms are $`O(\kappa^5(B+\delta))`$. Absorb the $`B\kappa^3q^2`$ term into a fraction of the negative $`B\kappa q^4`$ term and a constant times $`B\kappa^5`$.

Take $`\ell=\ell_5`$ in the bounded-$`\beta_L`$ regime and $`\ell=\ell_3`$ in the divergent regime. Shifting the integral to $`q+i/\ell`$ is valid by periodicity and analyticity. For $`t_0/2\le t\le 2t_0`$ the contour bound yields

```math
|U_d(t)|\le \frac{C'}{\ell}\exp\!\left[-\frac{d-v_*t}{\ell}\right].
```

In the first regime $`t_0B/\ell^5=1/3`$ and $`t_0\delta/\ell^3`$ stays bounded, so rescaling $`q=p/\ell`$ reduces the integral bound to a quartic exponential in $`p`$. In the second regime $`t_0\delta/\ell^3=2`$ and $`t_0B/\ell^5=(3\beta_L^{5/3})^{-1}\to0`$, so the quadratic exponential suffices. Both choices have $`\ell\to\infty`$ and $`\ell=o(L)`$. For $`0\le t\lt t_0/2`$ the same exponential bound holds with $`C'`$ in place of $`C'/\ell`$ by bounding the unscaled integral directly.

Now put $`t=(L+s\ell)/v_*`$ and rescale the contour to $`z=p+i`$. The expansion

```math
E(q)=v_*q-\frac{\delta}{6}q^3+
\left(-\frac{3B}{5}+\frac{\delta}{120}\right)q^5
+O((B+\delta)|q|^7)
```

gives the phase $`z(x+y-s)+z^5/5+\beta z^3/3`$ for $`\ell=\ell_5`$, with $`x=i/\ell`$ and $`y=j/\ell`$. For $`\ell=\ell_3`$ the quintic terms vanish and the phase is $`z(x+y-s)+z^3/3`$. The rescaled integrands are dominated respectively by quartic and quadratic exponentials from the contour bound, so convergence is uniform for $`x,y,s`$ on compact sets. Multiplying the phase-adjusted lattice matrix by $`\ell`$ gives its kernel in the step-function embedding with mesh $`1/\ell`$. The bound $`C'e^{s-x-y}`$ controls the tails in Hilbert–Schmidt norm uniformly for bounded $`s`$. This proves the block and half-line limits, including the claimed control of vanishing or growing normalized block widths.

The same bound excludes an earlier crossing that could escape the compact-$`s`$ limit. For $`t_0/2\le t\le(L-S\ell)/v_*`$, summing the squares over $`i,j\ge0`$ bounds the squared norm by $`C''e^{-2S}`$. The interval $`0\le t\lt t_0/2`$ instead has squared norm at most $`C''\ell^2e^{-L/\ell}`$. Taking any sufficiently large fixed $`S`$, uniformly convergent singular values on the remaining bounded window then pin the infimum of positive-capacity times to the unique limiting threshold.

## Positivity and uniqueness of the delay

The full-line integral transform with kernel $`F_\beta(x+y)`$ is a self-adjoint unitary $`A_\beta`$. In Fourier space it acts by reflection and the unit-modulus multiplier $`\exp[i(k^5/5+\beta k^3/3)]`$. After translating the receiving coordinate, the squared singular spectrum of $`H_{\beta,s}`$ is that of the projection $`A_\beta P_{[0,\infty)}A_\beta`$ compressed to $`[-s,\infty)`$. Its top eigenvalue is continuous and strictly increases from zero to one. Continuity follows from the Hilbert–Schmidt kernel. Strictness follows from the variational principle on nested intervals. If equality held for two distinct intervals, padding the smaller-domain maximizing eigenfunction by zero would produce a nonzero maximizing eigenfunction on the larger domain with a zero interval. The uncompressed projection applied to such a function is analytic, by the translated contour bound on $`F_\beta`$, so this cannot occur. The endpoints follow from the exponential kernel bound at large negative $`s`$ and strong convergence of the growing compression to the full projection at large positive $`s`$.

There is zero capacity at the ballistic front for every finite $`\beta\ge0`$. Choose $`a>0`$ so that $`a^5+\beta a^3=1`$ and substitute $`z=a(r+i)`$. Set $`w=a^5`$, and

```math
f(r)=-r^4+2r^2-1/5,\qquad g(r)=-r^2+1/3.
```

For $`x\geq0`$ the contour formula gives

```math
|F_\beta(x)|\le \frac{a e^{-ax}}{\pi}\int_0^\infty
e^{wf(r)+(1-w)g(r)}\,dr.
```

Hölder's inequality bounds this integral by the larger of the integrals of $`e^f`$ and $`e^g`$. The latter is $`e^{1/3}\sqrt\pi/2`$. For the former, split at $`3/2`$, maximize $`f`$ on the first interval, and bound the second by the exponential of the tangent at $`3/2`$, where $`f`$ is concave. This yields $`\int_0^\infty e^{f(r)}dr\le(3/2)e^{4/5}+e^{-61/80}/(15/2)\lt 3.401`$. Therefore

```math
\|H_{\beta,0}\|^2\le \|H_{\beta,0}\|_{\rm HS}^2
=\int_0^\infty x|F_\beta(x)|^2\,dx
<\frac{3.401^2}{4\pi^2}<0.294.
```

This proves $`s_\beta>0`$. Under the rescaling $`x\mapsto\beta^{1/3}x`$, one has $`\beta^{1/3}F_\beta(\beta^{1/3}x)\to\mathrm{Ai}(x)`$ by setting $`z=\beta^{-1/3}(p+i)`$ in the contour formula. For large $`\beta`$ the real part of the resulting polynomial exponent is bounded above by a negative quadratic in $`p`$ plus a constant. The same exponential kernel tails give Hilbert–Schmidt convergence on each translated half-line and uniform convergence on bounded delays. This proves the normalized continuum threshold limit quoted above.

## Robustness against dark-momentum loss

Curvature detuning changes the Hamiltonian phase, whereas a vacuum reservoir with an exact dark momentum changes its magnitude. The [dark-loss theorem](dark-loss.md) exhibits fixed-strength quadratic loss that dominates either designed coherent front: the delay and access widths then grow as the square root of distance. The order of the dark zero is an independent reservoir-design resource. Local third-difference jumps retain the fifth-order coherent front, whereas second-difference jumps introduce a fourth-order dissipative scale.

## Relation to front asymptotics

Airy and higher-order stationary-phase kernels already appear in free-particle quantum-walk amplitudes and free-fermion fronts. Here the relevant operator arises by keeping the spatially accessible output block of an arbitrary bosonic input. Its largest singular value squared controls whether that spatial channel has positive unassisted quantum capacity. The detuning calculation gives a tuning tolerance for this communication threshold as the separation grows. [Bhandari and Durganandini, *Light-cone and local front dynamics of a single-particle extended quantum walk*](https://arxiv.org/abs/1903.07838) · [Eisler and Rácz, *Full Counting Statistics in a Propagating Quantum Front and Random Matrix Spectra*](https://arxiv.org/abs/1211.2321)
