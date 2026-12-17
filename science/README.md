# Scientific account

A passive lattice maps each prepared spatial input mode to its receiver image and to modes that remain outside the receiver. Quantum capacity first becomes positive when a spatial mode delivers more than half of its power to the receiver. The edge of the lattice propagator controls the earliest time at which that is possible.

1. [Channel and operating assumptions](channel.md) derive the exact half-transmissivity test and the rate for finite apertures.
2. [First capacity crossing](front.md) proves convergence of the entire transfer block, identifies the limiting threshold, and rules out any earlier crossing.
3. [Dispersion and tuning](dispersion.md) changes the exponent with a reciprocal first- and third-neighbor design and proves the crossover back to the cubic front.
4. [Finite endpoint apertures](apertures.md) gives the critical spatial access and the capacity windows.
5. [Dark-momentum loss](dark-loss.md) gives the unconditional capacity crossover under local vacuum reservoirs, a reservoir-order design rule, and the all-time access obstruction when dissipation dominates.
6. [Prior work](../references/RELATED_WORK.md) distinguishes established ingredients from the consequences for latency and endpoint access. [Verification](../verification/README.md) reproduces the finite calculations.

Propagation is free and static between preparation and extraction in the coherent model; the dark-loss extension uses specified time-independent vacuum Markovian reservoirs with all emissions unobserved. The model resolves elapsed propagation time, the number of addressable input and output sites, and the mean photon allowance per independent channel use. A clocked device would additionally require a model of endpoint control and reset.
