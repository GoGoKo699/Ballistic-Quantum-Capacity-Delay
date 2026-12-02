# The first capacity crossing

Write $`n=L+i+j`$ for a site-to-site displacement, where $`i,j\ge0`$ are distances measured inward from the receiver and sender edges. The matrix from the [channel model](channel.md) has entries

```math
M_{ij}(t)=U_{L+i+j}(t),\qquad
U_n(t)=\frac{1}{2\pi}\int_{-\pi}^{\pi}e^{i(nk-t\epsilon(k))}\,dk.
```

Entrywise front asymptotics identify the waveform. To bound the performance of every spatial encoding, we need convergence of the entire transfer operator.

## Cubic front and operator convergence

Suppose the maximum $`v_*=\epsilon'(k_*)>0`$ is unique modulo $`2\pi`$ and nondegenerate, so $`\epsilon''(k_*)=0`$ and $`\gamma=-\epsilon'''(k_*)>0`$. Set

```math
t_0=\frac{L}{v_*},\qquad
\ell=\left(\frac{\gamma t_0}{2}\right)^{1/3},\qquad
t=\frac{L+s\ell}{v_*}.
```

At fixed $`s`$, remove the unit-modulus carrier $`e^{i(nk_*-t\epsilon(k_*))}`$ from $`U_n(t)`$. This corresponds to passive phase changes at the two endpoints. The scaled transfer converges to the kernel

```math
H_s(x,y)=\mathrm{Ai}(x+y-s), \qquad x,y\ge0 .
```

The lattice convergence is in Hilbert–Schmidt norm under the isometric step-function embedding $`e_j\mapsto\sqrt{\ell}\,\mathbf 1_{[j/\ell,(j+1)/\ell)}`$, uniformly for $`s`$ in compact intervals. The same convergence holds for the restriction to scaled intervals $`[0,a]`$ and $`[0,b]`$ when the numbers of sites divided by $`\ell`$ tend to $`a,b`$, including infinity.

To see this, center the integral at $`k_*`$ and shift the contour to imaginary part $`1/\ell`$. The trigonometric dispersion is analytic and the integral is periodic since $`n`$ is an integer. On the shifted contour its imaginary part is $`\epsilon'(k)/\ell+O(\ell^{-3})`$ uniformly. There is a constant $`c>0`$ such that $`\epsilon'(k)\le v_*-c\,\mathrm{dist}(k,k_*)^2`$, with distance on the momentum circle. For $`t`$ comparable to $`t_0`$ this gives

```math
|U_n(t)|\le \frac{C}{\ell}
\exp\left(-\frac{n-v_*t}{\ell}\right).
```

In fact the integral of the remaining Gaussian is $`O(\ell^{-1})`$, since $`t/\ell`$ is of order $`\ell^2`$. On rescaling the shifted momentum as $`k=k_*+(u+i)/\ell`$, the expansion of the phase after carrier removal gives $`(u+i)(n-v_*t)/\ell+(u+i)^3/3`$. The errors tend to zero for bounded $`u`$, since $`t/t_0\to 1`$. The Gaussian bound on the shifted contour gives dominated convergence uniformly in bounded $`(n-v_*t)/\ell`$. This is the contour representation of $`\mathrm{Ai}`$. Throughout the step-function embedding the kernel has an integrable squared envelope proportional to $`e^{-2(x+y-s)}`$, which gives the operator convergence claimed above. Multiplication by the aperture indicators gives the finite-width and one-sided versions.

## The limiting crossing

The argument below also applies to the fifth-order and detuned kernels in [Dispersion and tuning](dispersion.md). Let $`\phi(p)`$ be $`p^3/3`$, $`p^5/5`$, or $`p^5/5+\beta p^3/3`$ with $`\beta\ge0`$. Denote the corresponding real Fourier kernel by $`A_\phi(x)`$. The operator $`\mathcal A_\phi`$ on the full line with kernel $`A_\phi(x+y)`$ reflects Fourier momentum and multiplies by $`e^{i\phi(p)}`$. It is a self-adjoint unitary because $`\phi`$ is odd. Let $`P_D`$ denote restriction by multiplication with the indicator of $`D`$. Translating the two external variables by $`-s`$ shows that $`H_s^2`$ is unitarily equivalent to

```math
P_{[-s,\infty)}\,\mathcal A_\phi P_{[0,\infty)}\mathcal A_\phi\,P_{[-s,\infty)}.
```

This is a compact compression of an orthogonal projection. Write $`\Lambda_\phi(s)=\|H_s\|^2`$. It is continuous by the same squared envelope, tends to zero as $`s\to-\infty`$, and tends to one as $`s\to+\infty`$ because the increasing projections converge strongly to the identity. It is strictly increasing. If the top eigenvalues for two nested half-lines were equal, a maximizing eigenvector from the smaller half-line extended by zero would maximize the quadratic form on the larger one. Its projection would then vanish on the added interval. The projection has a real-analytic representative there and on the entire real line. Indeed the contour for $`A_\phi`$ can be shifted above the real axis, giving exponential decay for large positive arguments and uniform bounds on complex neighborhoods of compact real intervals. These bounds allow analytic continuation locally inside the kernel integrals. Vanishing on an interval would force the projected eigenvector to vanish identically, contrary to its positive eigenvalue. The same reasoning rules out value one at any finite $`s`$: an eigenvector attaining one must belong to the full projection's range, while also vanishing on the complementary half-line.

At the ordinary ballistic time $`s=0`$, the trace is

```math
\mathrm{Tr}(H_0^2)=\int_0^\infty u\,\mathrm{Ai}(u)^2\,du
=\frac{\sqrt{3}}{18\pi}.
```

For the identity, put $`f=\mathrm{Ai}`$. Integrating the derivative of $`u(f'^2-uf^2)`$ and using $`f''=uf`$ gives $`\int f'^2=2\int u f^2`$ on the positive half-line. Integration by parts in $`\int f f''`$ then gives $`-f(0)f'(0)/3`$ for the trace. Its value is below $`1/2`$ and bounds $`\Lambda_\phi(0)`$ from above. The tuned and detuned trace bounds give the same conclusion by a shifted-contour argument. Thus all three limiting families cross one half exactly once, at a positive $`s_*`$. The computed cubic crossing is $`s_*\simeq1.822343`$ in the normalization above.

## Excluding an earlier crossing

Let $`t_{\mathrm{cap}}(L)`$ be the infimum of times with strictly positive capacity between the two half-lines. Compact-uniform operator convergence proves that the threshold has been crossed at every fixed $`s>s_*`$ for sufficiently large $`L`$. On a fixed compact interval of $`s\lt s_*`$ it proves zero capacity. Both assertions use the operator-norm criterion in [the channel model](channel.md).

It remains to exclude times with scaled offset tending to minus infinity. For $`t_0/2\le t\le t_0`$ the shifted-contour bound above holds with a uniform $`C`$. Summing the squared entries gives $`\|M(t)\|^2\le C' e^{2s}`$, using the geometric sums over $`i,j`$. For $`0\le t\lt t_0/2`$ the same contour with the integral bounded by a constant gives $`\|M(t)\|^2\le C''\ell^2 e^{-L/\ell}`$. These estimates cover the entire prefront. Consequently

```math
t_{\mathrm{cap}}(L)=\frac{L+s_*\ell+o(\ell)}{v_*}.
```

At the threshold the limiting best transmissivity equals one half. The result concerns the infimum of times with positive capacity and does not require strict monotonicity of the finite-lattice channel after that time. The [aperture analysis](apertures.md) treats finite sender and receiver widths, where arrival can occupy a bounded interval of scaled times.
