# Capacity fronts under local dark-momentum loss

Perfect alignment of a waveguide's fastest momentum with a reservoir dark momentum does not by itself preserve its lossless communication front. The order with which dissipation vanishes around that momentum matters. This section retains the single terminal extraction, independent vacuum initialization, passive endpoint mode control and unconditional coding model of [the channel account](channel.md). All emitted bath modes are discarded; no successful trajectory is selected or renormalized.

## An unconditional channel with a dark momentum

Use either of the two explicit reciprocal dispersions in the [lossless front account](front.md) and [the tuned dispersion](dispersion.md), with no curvature detuning in the quintic example. Let the carrier be the fastest momentum $`k_*=\pi/2`$, with speed $`v_*`$. In carrier coordinates $`q=k-k_*`$, the dispersion after subtracting its carrier value has expansion

```math
E(q)=v_*q-\frac{c_m}{m}q^m+O(q^{m+2}),\qquad m\in\{3,5\},\quad c_m>0.
```

For nearest-neighbor hopping, $`c_3=v_*/2`$. For the undetuned first-/third-neighbor design, $`c_5=3B`$ and $`v_*=8B`$ in the notation of [the dispersion account](dispersion.md).

In addition to the Hamiltonian, introduce vacuum Markovian loss through translates of one finite-difference jump, of integer order $`r\ge1`$:

```math
J_j=\sqrt{\kappa_L}\sum_{h=0}^{r}(-1)^h\binom rh e^{-ihk_*}a_{j+h}.
```

The dissipator convention is $`\mathcal D[J](\rho)=J\rho J^\dagger-\{J^\dagger J,\rho\}/2`$. The mode at $`k_*`$ is exactly dark. The annihilation-amplitude decay at momentum $`k_*+q`$ is $`\kappa_L(2-2\cos q)^r/2`$. This supplies a passive vacuum-noise channel, not a unitary evolution on a conditioned no-emission subspace.

The one-particle transfer between facing apertures has carrier-removed entries

```math
K_{ij}^{(L)}(t)=\frac{1}{2\pi}\int_{-\pi}^{\pi}
\exp\!\left(i[(L+i+j)q-tE(q)]-\frac{\kappa_Lt}{2}(2-2\cos q)^r\right)dq .
```

The joint lattice-and-bath passive dilation is a linear annihilation-operator transformation. Restricted to the receiver, it has signal matrix $`K^{(L)}`$ and vacuum environment matrix $`W`$ with $`WW^\dagger=I-K^{(L)}K^{(L)\dagger}`$, by the canonical commutators. Singular input/output modes therefore give a bank of quantum-limited pure-loss channels with power transmissivities the squared singular values of $`K^{(L)}`$. The bath is included in their complements. Thus **unassisted quantum capacity is positive exactly when** $`\|K^{(L)}(t)\|^2>1/2`$, also at every fixed positive mean photon allowance. This includes arbitrary cross-mode codes: if all singular transmissivities are at most one half, the product antidegrading simulation from [the channel account](channel.md) applies to the entire output. Finite apertures have the same mode rule, and the compact half-line operator has a maximizing singular mode.

## Crossover theorem

Put

```math
t_0=\frac{L}{v_*},\qquad
\ell=(c_m t_0)^{1/m},\qquad
d=(\kappa_L t_0)^{1/(2r)},\qquad
w=\max(\ell,d).
```

The comparison includes fixed positive loss and loss that vanishes with separation. More generally suppose $`w=o(L)`$, and take any sequence on which

```math
\alpha_L=(\ell/w)^m\to\alpha,\qquad
\beta_L=(d/w)^{2r}\to\beta.
```

Both limiting coefficients are in $`[0,1]`$ and at least one equals one. Define the real kernel

```math
F_{m,r;\alpha,\beta}(z)=\frac1{2\pi}\int_{\mathbb R+ia}
\exp\!\left(i(zp+\alpha p^m/m)-\beta p^{2r}/2\right)dp,\qquad a>0,
```

and the Hankel operator $`H_s`$ with kernel $`F_{m,r;\alpha,\beta}(x+y-s)`$ on two facing half-lines. The shifted integral is absolutely convergent and independent of $`a`$. Reality follows from the paired real-momentum integrand or its oscillatory limit. Let $`s_*`$ be the unique real solution of

```math
\|H_{s_*}\|^2=\tfrac12.
```

Then the infimum of times with positive unassisted quantum capacity is

```math
t_{\rm cap}(L)=\frac{L+(s_*+o(1))w}{v_*}.
```

Apertures satisfying $`A/w\to a_S`$ and $`B/w\to a_R`$ have the corresponding restricted kernel on $`[0,a_R]\times[0,a_S]`$. At fixed scaled time, a limiting squared norm strictly above (below) one half implies positive (zero) capacity for sufficiently large separation. In any bounded scaled window each aperture must have width of order at least $`w`$; sufficiently large constant multiples of $`w`$ suffice at a fixed delay above the half-line crossing.

For ordinary quadratic loss ($`r=1`$), the dimensionless competition is $`b_L=\kappa_Lt_0/\ell^2`$. In the finite-$`b`$ regime an equivalent normalization uses $`\ell`$ instead of $`w`$, with multiplier $`\exp(ip^m/m-bp^2/2)`$. For each $`b`$ in this range the crossing is strictly after ballistic time, as proved below. When $`b_L\to\infty`$, the Gaussian kernel on width $`d`$ has a universal positive crossing

```math
G(z)=\frac{e^{-z^2/2}}{\sqrt{2\pi}},\qquad s_G\simeq 2.0729501208.
```

The crossing value is a numerical estimate; its existence, positivity and uniqueness are analytic. The crossover damping rates are $`\kappa_L\asymp L^{-1/3}`$ for the ordinary cubic front and $`\kappa_L\asymp L^{-3/5}`$ for the tuned quintic front (with all Hamiltonian scales fixed). Both displays count propagation time and spatial access, not bath-engineering work, mode-control latency or reset cost.

## Proof: uniform lattice limit and exclusion of earlier times

For both dispersions the lossless contour estimate in [the front proof](front.md) and [the tuned proof](dispersion.md) takes the form, for $`0\lt a\le1`$ and real $`q\in[-\pi,\pi]`$,

```math
\mathrm{Im}E(q+ia)\le v_*a-c a|q|^{m-1}+C a^m .
```

Here any fixed inverse-length bound on the contour shift suffices. For the loss polynomial $`D_r(z)=(2-2\cos z)^r`$, the real-axis lower bound is $`D_r(q)\ge c_r|q|^{2r}`$. Because its first derivative is bounded by $`C_r(|q|+a)^{2r-1}`$ on the segment from $`q`$ to $`q+ia`$, integration along that segment and Young's inequality give

```math
\mathrm{Re}D_r(q+ia)\ge c'_r|q|^{2r}-C'_r a^{2r}.
```

Shift the Fourier contour to imaginary part $`1/w`$. It is valid since the lattice coefficients have integer displacement and their analytic integrands are periodic. For $`t`$ between $`t_0/2`$ and $`2t_0`$, the exponential after extracting $`\exp(-(L+i+j-v_*t)/w)`$ is bounded by

```math
C\exp\!\left(-c\frac{t}{w}|q|^{m-1}-c'\kappa_Lt|q|^{2r}\right).
```

The positive residual terms are bounded because $`t/w^m`$ and $`\kappa_Lt/w^{2r}`$ are bounded. On rescaling $`q=p/w`$, at least one of the two negative coefficients is bounded below since $`w`$ is the maximum of the two widths. Therefore

```math
|K_{ij}^{(L)}(t)|\le \frac{C}{w}\exp\left(-\frac{L+i+j-v_*t}{w}\right).
```

For fixed $`t=(L+sw)/v_*`$, Taylor expansion on the scaled contour gives the phase $`p(x+y-s)+\alpha p^m/m`$ and damping $`-\beta p^{2r}/2`$, where $`x=i/w`$, $`y=j/w`$. The corresponding bounded-contour integrands converge with the integrable majorants above. Errors from higher Taylor terms vanish since $`w\to\infty`$; the factor $`t/t_0\to1`$ uses $`w=o(L)`$. Under the isometric embedding $`e_i\mapsto\sqrt w\,\mathbf1_{[i/w,(i+1)/w)}`$, the kernel has the squared-integrable uniform envelope $`C e^{s-x-y}`$. This establishes Hilbert–Schmidt convergence uniform on compact scaled-time intervals, hence convergence in operator norm. Restriction to the scaled apertures follows by multiplication by their indicators. The same exponential envelope holds for the continuum kernel by a shifted contour; the contour integrals are analytic in bounded complex neighborhoods, with exponential decay in positive real argument.

The possibility of an earlier crossing escaping every compact scaled window must also be ruled out. Summing the squared lattice bound on $`t_0/2\le t\le t_0`$ gives $`\|K^{(L)}(t)\|^2\le C'e^{2s}`$. For $`0\le t\lt t_0/2`$, use a time-adapted contour width $`w_t=\max(\ell (t/t_0)^{1/m},d(t/t_0)^{1/(2r)},1)`$ and shift by $`1/w_t`$. The residual terms remain bounded; when $`w_t>1`$ one negative coefficient after scaling is of constant order, and when $`w_t=1`$ the integral bound is constant. The summed squared kernel bound is $`C'e^{-2(L-v_*t)/w_t}\le C'e^{-L/w}`$ for large $`L`$ since $`w_t\le w`$. Hence the entire early region is uniformly below threshold as $`L\to\infty`$.

## Proof: existence, uniqueness and sign of the crossing

Let $`A`$ be the full-line convolution-reflection transform with kernel $`F(x+y)`$. Its Fourier multiplier has modulus $`e^{-\beta p^{2r}/2}`$, so $`A`$ is a contraction (unitary when $`\beta=0`$). Translating the output variable identifies $`H_s`$ with $`P_{[-s,\infty)} A P_{[0,\infty)}`$. The norm is continuous in $`s`$ by Hilbert–Schmidt convergence and tends to zero as $`s\to-\infty`$ by the exponential tail.

The norm rises strictly: an extremizing input exists by compactness and its full response is analytic in the output variable by the shifted kernel bound and Cauchy–Schwarz. Its nonzero norm on the earlier receiving half-line prevents it from vanishing on the interval added at a later delay. This increases the norm of the same input. The norm is nonzero at every finite delay because the nonzero analytic kernel cannot vanish identically on the two half-lines' product. As $`s\to+\infty`$, it tends to one: take norm-one smooth packets supported on the positive half-line, dilated to arbitrarily broad support so their Fourier mass concentrates near zero. The full-line transform's norm on these packets tends to one, and taking the growing receive half-line then captures arbitrarily much of that norm. At each finite delay the compact operator's norm is strictly below one: for $`\beta>0`$ any nonzero square-integrable input loses full-line norm, and for $`\beta=0`$ the analytic response cannot vanish on the excluded half-line. This proves the unique crossing. With compact-uniform convergence and the earlier-time bound it also proves the stated first-time law.

Some signs can be certified without computing an eigenvalue.

- If $`\beta=0`$, the existing cubic and quintic trace bounds prove positive $`s_*`$.
- If $`\alpha=0`$, the multiplier $`e^{-p^{2r}/2}`$ defines a positive contraction $`C`$ on the full line. The reflection maps the sending half-line onto its orthogonal half-line. With $`P=P_{[0,\infty)}`$, the norm at zero offset obeys $`\|PC(I-P)\|=\|P(C-I/2)(I-P)\|\le1/2`$. Thus the squared norm is at most one quarter, so the crossing is strictly positive. For the quadratic Gaussian the sharper trace is $`\int_0^\infty zG(z)^2dz=1/(4\pi)`$.
- For mixed quadratic loss and either coherent dispersion use the equivalent coherent-width normalization with phase coefficient one and quadratic coefficient $`b\ge0`$. In the cubic case choose $`a>0`$ with $`a^3+ba^2/2=1`$. After shifting by $`ia`$,

```math
|F(z)|\le\frac{e^{-az+a^3/3+ba^2/2}}{2\sqrt{\pi(a+b/2)}},\qquad
\|H_0\|_{\rm HS}^2\le\frac{e^2}{16\pi}<\frac12 .
```

For the quintic choose $`a^5+ba^2/2=1`$. Rescale the shifted contour by writing $`p=a(u+i)`$. The real part of the exponent excluding the spatial factor is a convex combination of

```math
f(u)=-u^4+2u^2-1/5,\qquad g(u)=1-u^2.
```

By Hölder, the integral over $`u\ge0`$ is no more than the larger of $`\int_0^\infty e^f du<3.401`$ (the [quintic bound](dispersion.md)) and $`\int_0^\infty e^g du=e\sqrt\pi/2<2.410`$. Consequently $`\|H_0\|_{\rm HS}^2<3.401^2/(4\pi^2)<0.294`$. Thus every mixed quadratic-loss crossing is strictly positive. For the general mixed higher-order-loss kernel we only assert a unique real crossing; no universal sign assertion is needed or made.

## Design rule: when does fixed loss change the exponent?

At fixed positive loss, $`m`$ is odd and $`2r`$ is even, so one term strictly dominates. Its associated width gives the positive delay and the two endpoint-access scales:

| Coherent phase | Local dark amplitude | Front width at fixed loss |
| --- | --- | --- |
| Cubic | first difference ($`r=1`$) | $`d\asymp L^{1/2}`$ |
| Cubic | second or higher difference | original $`\ell\asymp L^{1/3}`$ |
| Quintic | first difference | $`d\asymp L^{1/2}`$ |
| Quintic | second difference | $`d\asymp L^{1/4}`$ |
| Quintic | third or higher difference | original $`\ell\asymp L^{1/5}`$ |

In the dissipative regimes the limiting kernel is the even Fourier transform of $`e^{-p^{2r}/2}`$; in the coherent regimes it is precisely the inherited lossless kernel. This is an order-of-darkness design rule, not an assertion that arbitrary finite-range bath generators can be replaced by this stencil without engineering costs. The local loss jumps use support on $`r+1`$ sites and coefficients proportional to binomial weights; their strength and spatial range are supplied resources. The theorem is for the exhibited Markovian vacuum reservoirs, fixed carrier alignment and the two coherent dispersions stated above.

For apertures, sum the squared contour estimate over the corresponding ranges to obtain

```math
\|K^{(L)}_{A,B}(t)\|^2\le C e^{2s}\min(A/w,1)\min(B/w,1).
```

This proves the necessary front-window access scale. Truncating the half-line kernel gives sufficiency using fixed large multiples of $`w`$ at any strictly supercritical scaled delay. When fixed loss dominates, the same spatial-access scale is necessary even without a front-window restriction: for $`t\ge t_0/2`$, Parseval on the loss-damped propagator gives $`\sum_n|K_n(t)|^2\le C(\kappa_Lt)^{-1/(2r)}`$ by the real-axis lower bound on $`D_r`$. Summing only the rows or columns of the shorter finite aperture yields $`\|K^{(L)}_{A,B}(t)\|^2\le C\min(A,B)/d`$ (one finite endpoint suffices). Together with the early-time bound, an $`o(d)`$ endpoint has zero capacity at **all** propagation times for large separation in this loss-dominated regime.

## Exact lattice foothold

For nearest-neighbor hopping choose $`\kappa_L=v_*`$ and $`r=1`$. Then

```math
e^{-itv_*\sin q-v_*t(1-\cos q)}
=e^{-v_*t}\exp(v_*t e^{-iq}).
```

The carrier-removed amplitude at integer displacement $`n\ge0`$ is exactly the Poisson mass $`e^{-v_*t}(v_*t)^n/n!`$ (zero for negative displacement). This directionality is the familiar coherent/dissipative cancellation, not a new claim of reservoir implementation. The quantum communication statement is that the **unconditional spatial block's** squared singular norm has a universal first positive-capacity crossing on the Gaussian front, rather than interpreting the Poisson amplitudes as independently selected success events.

Run [the verification](../verification/README.md) for the Gaussian crossing, the mixed-kernel estimates and exact Poisson lattice comparisons. The model does not yet include bath temperature, dark-carrier mismatch, collective bath memory, finite pump work, or time-dependent mode loading.
