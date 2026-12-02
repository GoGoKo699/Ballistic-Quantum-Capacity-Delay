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

In each row the threshold is the unique crossing of half transmissivity by the best spatial mode. The same threshold applies at every fixed positive mean photon budget. Each endpoint needs a number of sites on the scale $`\ell`$ to transmit near the front. The scientific account gives the critical width for equal intervals and the sensitivity of the fifth-order front to detuning.

## Read and reproduce

- [Scientific account](science/README.md)
- [Learning bridge](learning/BRIDGE.md) and [30 milestones](learning/MILESTONES.md)
- [Verification](verification/README.md)
- [Prior work](references/RELATED_WORK.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
