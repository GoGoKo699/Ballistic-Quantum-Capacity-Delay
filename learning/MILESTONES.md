# Learning map for ballistic quantum capacity

The first 12 milestones join the dynamics of a passive lattice to the operational meaning of quantum capacity. The remaining 18 follow the proof from spatial mode matching to the delay law, the aperture threshold and the detuning crossover. The [bridge to Preskill](BRIDGE.md) gives the channel-theory reading route. The [scientific account](../science/README.md) contains the full statements and proofs.

## Phase I · Background and preliminaries

### M01 Number-conserving dynamics

**What does passive hopping do to a bosonic mode?** Explain how a quadratic, number-conserving Hamiltonian mixes mode amplitudes while preserving total photon number. Relate its one-particle generator to the evolution of general multi-photon input states.

**Depends on** no earlier milestone. [Waveguide channel](../science/channel.md)

### M02 Dispersion of a lattice

**How does a translation-invariant hopping rule become a function of momentum?** Describe how Fourier modes diagonalize the one-particle generator. Connect the finite hopping range to a finite trigonometric polynomial $`\epsilon(k)`$ and to its analytic continuation.

**Depends on** M01. [Front at fixed dispersion](../science/front.md)

### M03 Ballistic arrival

**Which velocity gives the reference arrival time?** Explain why a wave packet near momentum $`k`$ moves at the group velocity $`\epsilon'(k)`$. Identify $`v_*`$ as the largest right-going group velocity and interpret $`L/v_*`$ as the reference time for the nearest-site gap $`L`$.

**Depends on** M02. [Ballistic scale](../science/front.md)

### M04 Sender, receiver and environment

**Which sites can each party access?** Identify the sender and receiver projections and recognize how cut-off windows and half-lines define different spatial resources. Connect the unobserved output sites to the complementary channel.

**Depends on** M01 and M03. [Waveguide channel](../science/channel.md) · [Endpoint apertures](../science/apertures.md)

### M05 Unitary dilation

**How can a unitary lattice produce loss?** Explain how preparing the other sites in vacuum and tracing out output sites gives a completely positive trace-preserving channel. Predict how the output changes if the receiver has access to more sites.

**Depends on** M01 and M04. [Preskill §§3.2 and 3.3.2](https://www.preskill.caltech.edu/ph219/chap3_15.pdf) · [Channel dilation](../science/channel.md)

### M06 Vacuum beam-splitter loss

**What does one transmissivity measure?** Read the output amplitude $`\sqrt{\eta}`$ and the corresponding transmitted fraction $`\eta`$ in a beam-splitter dilation. Explain why two vacuum attenuators in series multiply their transmissivities.

**Depends on** M05. [Preskill §3.4.3](https://www.preskill.caltech.edu/ph219/chap3_15.pdf) · [One-mode example](BRIDGE.md#one-mode-and-its-environment)

### M07 Complementary channels

**When can the environment simulate the receiver?** Construct the extra attenuator of transmissivity $`\eta/(1-\eta)`$ for $`\eta\leq1/2`$. Explain the antidegradability condition and connect it to the zero-rate converse.

**Depends on** M05 and M06. [Preskill §10.7.3](https://www.preskill.caltech.edu/ph219/chap10_6A_2022.pdf) · [Capacity threshold](../science/channel.md)

### M08 Coherent information at finite energy

**What makes a pure-loss mode usable at a positive rate?** Express coherent information as receiver entropy minus environment entropy. For a thermal input of finite positive mean photon number, use monotonicity of thermal entropy to find its sign on either side of $`1/2`$.

**Depends on** M06 and M07. [Preskill §§10.7.1–10.7.3](https://www.preskill.caltech.edu/ph219/chap10_6A_2022.pdf) · [Finite-energy achievability](../science/channel.md)

### M09 Singular vectors as spatial modes

**How do two independent choices of mode basis reveal a transfer block?** Interpret right singular vectors as inputs and left singular vectors as matching outputs. Explain how superposing site amplitudes can give a larger transmissivity than any one site pair.

**Depends on** M04 and M06. [Two-site example](BRIDGE.md#two-sites-can-make-one-stronger-mode) · [Transfer modes](../science/channel.md)

### M10 Norms and access to many sites

**Which matrix norm maximizes transfer over all normalized wave packets?** Use the operator norm and explain how the Hilbert–Schmidt norm can control it through a sum over all site pairs. Relate this inequality to tail estimates for half-line access.

**Depends on** M09. [Norm convergence](../science/front.md)

### M11 Front coordinates

**Why measure the excess travel distance in units of a growing width?** Interpret $`s=(v_*t-L)/\ell`$ and scaled offsets $`i/\ell,j/\ell`$. Connect fixed $`s`$ to a family of propagation times within the front window as $`L`$ grows.

**Depends on** M03, M04 and M10. [Front scaling](../science/front.md)

### M12 The communication task

**What exactly must a positive-capacity waveguide deliver?** Combine the spatial access model, vacuum initialization, arbitrary coding across independent uses, and terminal decoding. Distinguish a signal at one output site, a positive asymptotic rate per use, and the propagation time at which that rate first becomes possible.

**Depends on** M04–M11. [Model and coding task](../science/README.md) · [Preskill §10.7](https://www.preskill.caltech.edu/ph219/chap10_6A_2022.pdf)

## Phase II · Narrative and innovation

### M13 The restricted propagator

**Why does the transfer block determine the full bosonic channel?** Use the unitarity of lattice evolution to determine the receiver's vacuum noise from the contraction mapping sender amplitudes to receiver amplitudes. Explain how local mode rotations reduce the resulting channel to independent vacuum attenuators.

**Depends on** M05, M06 and M09. [Channel reduction](../science/channel.md)

### M14 A threshold for arbitrary codes

**When can several individually weak modes carry quantum information together?** Build the product antidegrading map when every transmissivity is at most one half. Use a single mode with greater transmissivity to give the matching positivity criterion, including under any fixed positive mean photon allowance.

**Depends on** M07, M08 and M13. [Capacity criterion](../science/channel.md)

### M15 Send and receive mode matching

**How would the two parties use the first transmissive spatial mode?** Describe preparing the right singular wave packet and collecting its left singular partner. Tie the optical mode operation to the number of controllable endpoint sites, the propagation deadline, and the ordinary quantum code used over repeated trials.

**Depends on** M09 and M13–M14. [Mode construction](../science/channel.md) · [Finite apertures](../science/apertures.md)

### M16 A matrix indexed by the sum of offsets

**Why does the geometry produce a Hankel matrix?** Trace a displacement between sites measured outward from the nearest send and receive edges and obtain $`L+i+j`$. Connect the matrix entries to a Fourier coefficient and see why a carrier phase can be removed by local mode phases.

**Depends on** M02, M04 and M13. [Restricted propagator](../science/front.md)

### M17 A cubic phase at the fastest ordinary front

**Which Taylor term fixes the ordinary front width?** At a nondegenerate maximum of group velocity, identify the cubic term of the dispersion about the maximizing momentum. Balance it against the scaled travel-distance mismatch to obtain the Airy phase and the $`L^{1/3}`$ width.

**Depends on** M02, M03, M11 and M16. [Cubic front](../science/front.md)

### M18 Controlling the early tail

**How can one bound transfer before the front uniformly over all wave packets?** Explain how shifting the momentum contour gives decay with outward displacement. Connect that decay to a summable bound on the restricted matrix and to a bound valid before the scaled crossing window.

**Depends on** M10 and M16–M17. [Contour estimate](../science/front.md)

### M19 From a profile to a limiting operator

**Why does convergence of individual amplitudes need a tail bound?** Embed the matrix as a step kernel and combine its local Airy limit with domination in Hilbert–Schmidt norm. Infer convergence of the best transmissivity, including for input modes chosen anew at each distance.

**Depends on** M10, M11 and M16–M18. [Front convergence](../science/front.md)

### M20 A compressed projection

**Why does the limiting half-line transmissivity increase with delay?** Interpret the full-line Airy transform as unitary and express the squared operator as a compression of a projection. Relate increasing $`s`$ to expansion of the compressed domain.

**Depends on** M11 and M19. [Half-line operator](../science/front.md)

### M21 The first positive-capacity time

**What makes the half-transmissivity crossing an earliest-time theorem?** Combine strict increase and continuity of the limiting top eigenvalue with the uniform bound at earlier times. Infer the asymptotic excess propagation time $`s_*\ell/v_*`$ and identify the role of the remainder.

**Depends on** M14 and M18–M20. [First-crossing theorem](../science/front.md)

### M22 The ordinary lattice benchmark

**How far below a usable channel is the ordinary ballistic front?** Use the analytical trace bound at $`s=0`$ to place the top eigenvalue below one half. Explain what the numerical estimate of $`s_*`$ adds to the analytic existence and uniqueness proof.

**Depends on** M19–M21. [Ordinary front and benchmark](../science/front.md)

### M23 Tuning the shape of the velocity maximum

**How do first- and third-neighbor hoppings change the delay law?** Locate the maximum of the tuned velocity and identify the cancellation of its quadratic curvature. Connect the quartic velocity deficit to a fifth-order Fourier phase and to an $`L^{1/5}`$ width at the same prescribed maximum velocity.

**Depends on** M02, M03 and M17. [Tuned lattice dispersion](../science/dispersion.md)

### M24 The fifth-order capacity crossing

**Which parts of the cubic proof carry to the flattened front?** Trace the modified contour bound and the generalized Airy transform to the compact operator and its crossing. Explain why a separate norm bound at the ballistic time certifies a strictly positive scaled delay for the tuned design.

**Depends on** M18–M21 and M23. [Fifth-order front](../science/dispersion.md)

### M25 Sensitivity to curvature detuning

**At what detuning do the cubic and fifth-order terms compete?** Identify the dimensionless ratio controlling the two terms in the scaled Fourier phase. Connect bounded ratio to the interpolating kernel and large ratio to the restored cubic front after changing the front scale. Contrast this Hamiltonian detuning with a vacuum reservoir that is dark at the carrier but has a quadratic decay around it.

**Depends on** M17–M19 and M23–M24. [Detuning crossover](../science/dispersion.md) · [Dark-loss crossover](../science/dark-loss.md)

### M26 The finite-aperture kernel

**What changes when both parties can address only a fixed scaled width?** Relate each accessible interval to the relevant restriction of the Hankel operator. Recover the finite-aperture positivity criterion by applying the same half-transmissivity test to that restricted operator.

**Depends on** M14, M15 and M19. [Aperture limit](../science/apertures.md)

### M27 The necessary scale of spatial access

**How small can the endpoint windows be while retaining a front-window communication opportunity?** Use a norm estimate to explain why an endpoint with $`o(\ell)`$ accessible sites misses the threshold in a bounded front window. For equal scaled windows, connect maximizing over delay to a critical aperture above which some arrival window permits positive capacity. Derive the corresponding access requirement for the dissipative scale and explain why Parseval gives an all-time obstruction there.

**Depends on** M10, M19 and M26. [Critical aperture](../science/apertures.md) · [Loss-dominated aperture obstruction](../science/dark-loss.md)

### M28 Reading the numerical evidence

**What does a computed crossing establish?** Explain how truncation and quadrature approximate the limiting Hankel operator and how finite-lattice calculations test entry into its scaling regime. Interpret the reported constants as numerical estimates alongside the analytical scaling, existence and uniqueness results. Verify the special coherent/dissipative matching where carrier-removed amplitudes are exact Poisson masses; explain why they are amplitudes, not heralding probabilities.

**Depends on** M21–M22 and M24–M27. [Front verification](../verification/verify_front.py) · [Dark-loss verification](../verification/verify_dark_loss.py)

### M29 From antecedents to the operational contribution

**Which pieces come from channel theory and front dynamics, and what does combining them resolve?** Attribute the pure-loss threshold, spatial singular-vector method and Airy correlations to their respective prior work. Explain how operator convergence and a uniform early bound supply a sharp first positive-capacity time for this access model. Attribute matched coherent/dissipative directionality to reservoir engineering, and distinguish the finite-time spatial communication threshold from frequency-domain transducer capacity.

**Depends on** M12–M14, M19 and M21–M25. [Scientific account](../science/README.md) · [Front proof](../science/front.md)

### M30 The complete physical story

**How do dispersion, aperture and coding jointly determine the propagation deadline?** Starting from the hopping law, identify the front scale, limiting transfer operator, optimal spatial mode and half-transmissivity crossing. State which clock and access resources the conclusion counts, and explain how changing curvature, reservoir darkness order or restricting either aperture changes the attainable communication window. Compare first-, second- and third-difference local jumps at fixed loss strength, and identify why the dark plane wave itself is not a finite-width communication mode.

**Depends on** M12 and M21–M29. [Full reading route](../science/README.md)
