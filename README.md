# Ballistic Quantum Capacity Delay

When can a passive lattice carry quantum information across a gap? In a bosonic lattice initially in vacuum outside the sender, the fastest wavefront arrives before the channel has positive unassisted quantum capacity. The delay depends on how much of the best spatial mode reaches the receiver.

With sender and receiver occupying facing half-lines at distance $`L`$, the first positive-capacity time is

```math
t_{\mathrm{cap}}(L)=\frac{L+s_*\ell+o(\ell)}{v_*}.
```

Here $`v_*`$ is the maximum group velocity and $`\ell`$ is the width of the front.

| Lattice dispersion | Front width | Threshold $`s_*`$, numerical |
| --- | --- | --- |
| Nearest-neighbor hopping | $`\ell=(L/2)^{1/3}`$ | 1.822343 |
| Tuned first- and third-neighbor hopping | $`\ell=(3L/8)^{1/5}`$ | 1.818883 |

In each row the threshold is the unique crossing of half transmissivity by the best spatial mode. The same threshold applies at every fixed positive mean photon budget. Each endpoint needs a number of sites on the scale $`\ell`$ to transmit near the front. For equal intervals the critical widths are about 1.6024 front widths in the cubic model and 1.9192 in the fifth-order model. The fifth-order scale persists when the nonnegative relative hopping detuning is of order $`L^{-2/5}`$ or smaller.

## What if the waveguide is lossy?

Vacuum baths with a collective dark momentum at the fastest carrier still change the front when loss is quadratic in the momentum mismatch. At fixed positive loss strength, both the cubic and the tuned fifth-order fronts acquire a Gaussian width proportional to the square root of the distance; the first positive-capacity crossing occurs about 2.072950 such widths after ballistic arrival.

Higher-order local finite-difference losses restore the original delay when the order of their amplitude zero exceeds half the coherent phase degree. A second-difference jump preserves the cubic front and a third-difference jump preserves the fifth-order front. The theorem gives the unconditional capacity crossover and the necessary two-sided endpoint widths, without selecting no-emission trials. [Dark-momentum loss and the crossover theorem](science/dark-loss.md)

## Read and reproduce

- [Scientific account](science/README.md)
- [Learning bridge](learning/BRIDGE.md) and [30 milestones](learning/MILESTONES.md)
- [Verification](verification/README.md)
- [Prior work](references/RELATED_WORK.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
