# From channel dilation to a ballistic capacity threshold

The educational anchor is John Preskill's *Quantum Information* lecture notes for Caltech Ph219/CS219. Use Chapter 3, updated October 2018, and Chapter 10, updated June 2025. The two chapters supply the language of a quantum channel, its environment, and reliably transmitted quantum information. [Chapter 3](https://www.preskill.caltech.edu/ph219/chap3_15.pdf) · [Chapter 10](https://www.preskill.caltech.edu/ph219/chap10_6A_2022.pdf)

| Read in Preskill | Use in the waveguide |
| --- | --- |
| §§3.2 and 3.3.2, quantum channels and Stinespring dilation | Evolve the full lattice unitarily, then restrict to the sites that the receiver can access. The other output sites form the environment. |
| §3.4.3, amplitude damping | Preskill's decay probability $`p`$ corresponds to $`1-\eta`$ when we restrict a matched waveguide mode to vacuum and one photon. The oscillator model extends this loss law to every photon-number sector. |
| §3.5.3, damped harmonic oscillator | Use the oscillator and vacuum field as a physical guide to photon loss. Our dilation comes from a fixed-time spatial restriction of coherent evolution. |
| §§10.7.1–10.7.3, coherent information, decoupling and degradability | Compare what reaches the receiver with what reaches its environment. Apply the coding theorem across independently initialized uses and use antidegradability to cover arbitrary encodings below the threshold. |

## One mode and its environment

Alice prepares a quantum state in an input mode. Bob collects a single output mode and the rest of the lattice is inaccessible at readout. For a vacuum environment and passive mixing, a one-photon excitation splits coherently as

```math
|1\rangle_A|0\rangle_E
\longmapsto \sqrt{\eta}\,|1\rangle_B|0\rangle_E
+ \sqrt{1-\eta}\,|0\rangle_B|1\rangle_E.
```

Here $`\eta`$ is a power transmissivity. The coefficient of Bob's one-photon term is an amplitude, $`\sqrt{\eta}`$. Two successive vacuum attenuators multiply their transmissivities. When $`0\leq\eta\leq 1/2`$, the environment's channel of transmissivity $`1-\eta`$ can simulate Bob's by adding a vacuum attenuator of transmissivity $`\eta/(1-\eta)`$. This is antidegradability. The simulation, applied to every use, rules out a positive unassisted quantum rate even when the sender codes across many uses.

When $`\eta>1/2`$, a thermal input of positive finite mean photon number $`N`$ has coherent information $`g(\eta N)-g((1-\eta)N)>0`$, where $`g(n)`$ is the entropy of a thermal mode of mean $`n`$. This supplies a positive achievable rate per use. The two sides of the threshold follow from complementary outputs of the same passive evolution. [Channel modes and capacity](../science/channel.md)

## Two sites can make one stronger mode

Consider two send sites and two receive sites with restricted one-particle propagator

```math
M=\frac{3}{8}\begin{pmatrix}1&1\\1&1\end{pmatrix}.
```

This toy block is a contraction and can be embedded in a passive unitary with vacuum ancillas. Picking a single send and receive site gives $`\eta=9/64`$. On the equal-amplitude input mode $`(1,1)/\sqrt{2}`$, the matching output amplitude is $`3/4`$, so $`\eta=9/16`$ and a positive rate becomes possible. The orthogonal input has zero transfer into these receive sites. The singular-value decomposition finds these input–output mode pairs for any fixed transfer block. [Spatial mode decomposition](../science/channel.md)

## From matched modes to first arrival

For the translation-invariant lattice, the transfer block at time $`t`$ contains propagator amplitudes at displacements $`L+i+j`$, where $`L`$ is the nearest-site distance and $`i,j`$ count outward from the two facing edges. At the fastest ballistic front, the Fourier phase nearly cancels its linear term. A cubic leading phase gives the ordinary Airy kernel on spatial and temporal scales set by $`\ell\propto L^{1/3}`$. In the tuned lattice, a fifth-order leading phase gives the same operator problem with a different kernel and $`\ell\propto L^{1/5}`$. [Front proof](../science/front.md) · [Tuned dispersion](../science/dispersion.md)

The project proves convergence of the restricted propagator in operator norm and controls times earlier than the scaled front. These steps turn a profile for individual amplitudes into a bound over all wave packets. The squared largest singular value crosses $`1/2`$ at a unique scaled delay for half-line access. Finite windows truncate the limiting operator and make the number of accessible sites a second resource. Numerical quadratures locate the crossings. The operator convergence and the crossing proofs establish the scaling laws. [Front proof](../science/front.md) · [Finite apertures](../science/apertures.md)

## Dark momentum is not enough

Add a local vacuum-loss jump formed by the first difference of neighboring sites, with its phase chosen to vanish exactly at the fastest momentum. The bath is inaccessible, so the open-system input–output commutators still determine a pure-loss dilation after singular-mode decomposition. Read Preskill §§3.5.3 and 10.7.1–10.7.3 again: the criterion is the unconditional power transmissivity, not its value conditional on receiving no bath record.

The first-difference decay is quadratic in the small mismatch from the carrier. A wave packet of wave number width of order the inverse cubic or fifth-order front width therefore accumulates growing attenuation over the travel time. The limiting Fourier multiplier has both the original phase and this dissipative magnitude. A width set by the square root of travel time resolves both the available spatial modes and the resulting Gaussian capacity delay. Increasing the order of the local difference raises the even order of the loss zero; when it exceeds the coherent phase degree, the lossless front is recovered. [Crossover and design rule](../science/dark-loss.md)

The [30 milestones](MILESTONES.md) follow this route from hopping and channel dilation to the earliest coding time, aperture requirements, and sensitivity to detuning.
