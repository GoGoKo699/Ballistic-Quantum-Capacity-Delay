# From a lattice propagator to a quantum channel

## The use of the waveguide

Consider a number-conserving quadratic bosonic chain with one oscillator per site of the infinite one-dimensional lattice. The translation-invariant single-particle Hamiltonian $`h`$ has finite hopping range and real dispersion $`\epsilon(k)`$. Set the lattice spacing and $`\hbar`$ to one. The maximum right-going group velocity is $`v_*=\max_k\epsilon'(k)>0`$.

The sender prepares arbitrary states on $`S=\{0,-1,\ldots,1-A\}`$. The receiver retains $`R=\{L,L+1,\ldots,L+B-1\}`$ at time $`t`$. Either interval can extend to a half-line. The nearest sites are distance $`L\ge 1`$ apart. The chain starts in vacuum outside the sender on each independent use and evolves freely to a single terminal extraction. Unassisted capacity allows local encoding and decoding and joint coding over independent uses. The elapsed time $`t`$ measures free propagation. Endpoint control, initialization and physical chain reuse have separate costs.

Let $`P_S`$ and $`P_R`$ be the single-particle projections onto the intervals. The transfer matrix and its largest power transmissivity are

```math
M(t)=P_R e^{-iht}P_S,\qquad \eta_{\max}(t)=\|M(t)\|^2 .
```

The norm is the operator norm on spatial wave functions. The half-line transfer is compact at finite $`t`$. An upward shift of the dispersion integral gives exponential decay in the site separation, so the squared entries are summable over both endpoint indices.

## Singular modes and capacity

The singular value decomposition defines local passive changes of modes. Each singular value $`\sqrt{\eta_j}`$ is the amplitude from an input mode to its matching receiver mode. The remaining output amplitude comes from an orthogonal vacuum mode with magnitude $`\sqrt{1-\eta_j}`$. The channel is a parallel bank of pure-loss beam splitters in these bases. Unpaired output modes are vacuum and unpaired inputs are lost. The mode changes and the direct sum of beam splitters act on the half-line bosonic Fock space by second quantization.

If every $`\eta_j\le 1/2`$, the environment can reproduce the receiver by attenuating each complementary output by $`\eta_j/(1-\eta_j)`$ and correcting its phase. This single antidegrading channel operates on the full output, including for codes entangled across modes and independent uses.

If $`\eta_{\max}>1/2`$, use the top right singular mode for encoding and the matching left singular mode for readout. A thermal input with mean photon number $`N>0`$ gives coherent information

```math
I_{\mathrm c}(N,\eta)=g(\eta N)-g((1-\eta)N),\qquad
g(x)=(x+1)\log_2(x+1)-x\log_2(x).
```

Here $`g(0)=0`$. The strict increase of $`g`$ gives a positive rate at any fixed positive mean photon allowance. For finite apertures, a spatial mode of a given support size can be synthesized with at most one fewer two-mode rotations than its support size, plus local phases. The quantum code across independent uses is a separate operation.

| Best transmissivity | Unassisted quantum capacity |
| --- | --- |
| $`\eta_{\max}\le 1/2`$ | Zero for every encoding |
| $`\eta_{\max}>1/2`$ | Positive at any fixed positive mean photon allowance |

## Rate for finite endpoint apertures

For a finite bank and total mean photon allowance $`E`$ per use, maximize $`\sum_{\eta_j>1/2} I_{\mathrm c}(N_j,\eta_j)`$ over $`N_j\ge 0`$ with $`\sum_j N_j\le E`$. For the upper bound, replace each sub-half mode by one with transmissivity $`1/2`$. Output attenuation implements the original bank. All modes of the enlarged bank are degradable. The sum of the marginal coherent informations minus the joint coherent information is the total correlation at the receiver minus the total correlation after applying the degrading channels. It is nonnegative by data processing. For one degradable mode at fixed mean input, data processing for relative entropy under the degrading attenuation gives the thermal optimum. In detail, the receiver and environment thermal reference states have means equal to those of the actual outputs. The degrading attenuator takes one thermal reference to the other. Each relative entropy is the thermal entropy minus the actual entropy because the logarithm of the reference state is affine in photon number. Comparing the two relative entropies gives the coherent-information upper bound attained by the thermal input. Half-transmissivity modes contribute zero. Concavity allows the same energy allocation across uses. A product of codes for the active modes attains the resulting maximum. See [channel theory references](../references/RELATED_WORK.md).

The threshold criterion also holds for the half-lines. The [front proof](front.md) determines the first time any singular mode clears it. In the [dark-loss extension](dark-loss.md), the same criterion follows from the unconditional passive vacuum-bath dilation, now including the bath in the channel environment.
