# Related work and attribution

[Main result](../README.md) · [Bibliography](references.bib)

A detector can report the wrong bit even when the preceding quantum operations are perfect. One way to reduce that error is to send several detectors the same answer. The resource question is where those extra copies of the answer can fit when the probes and helpers are already occupied.

## Noisy measurements

**Preprocessing channels.** [Zhou, Michalakis and Gefen](https://arxiv.org/pdf/2210.11393v3) distinguish optimization over quantum channels from optimization over unitaries. Theorem 11 exhibits a strict gap for a classically mixed state. Theorem 14 gives a sufficient condition for asymptotic recovery of scalar quantum Fisher information. Under its regularity assumptions, an informative measurement with sufficiently few outcomes can be followed by an encoder operating below the detector channel's classical capacity. The discussion on page 17 gives a linear upper bound on the number of ancillary qubits sufficient to implement the channels.

Their Fig. 3(c) and Eqs. (127)–(129) give a particularly close example. The input is a product of diagonal qubit states with a bias bounded away from zero. The circuit keeps one bit after sorting, discards the other outputs, then uses clean qubits to repeat that bit. Its asymptotic Fisher fraction is two over pi. The general theorem permits finer encodings. The paper's outlook raises the problem of different parameters requiring incompatible preprocessing.

Here a unitary must keep distinct input basis labels distinguishable before detection. Assigning many likely labels the same protected prefix works only if enough suffixes remain to distinguish them. The proof finds such an assignment for three scores at once and gives a converse covering arbitrary unitaries, even those with no explicit code. The center can approach maximal mixing while the detector contrast also decreases.

**Pure probes and repeated reports.** [Len et al.](https://arxiv.org/pdf/2109.01160v2), Theorem 1 and Supplement F, recover asymptotically ideal sensitivity by global unitary control for pure encoded states and independent informative measurements. A pure state and its local tangent span at most two dimensions. At maximal mixing every basis vector already carries probability. This difference matters even for a single scalar parameter.

The repetition idea has earlier precedents. [Dall'Arno, D'Ariano and Sacchi](https://arxiv.org/pdf/1009.3127v2), Sec. II, Eq. (4), copy an observable's eigenlabel into several systems before noisy measurements. [Linden and Skrzypczyk](https://arxiv.org/pdf/2203.02593v3), Secs. III–IV and Fig. 4, study how to simulate a measurement using other devices, prepared auxiliary systems and processing. The present resource constraint counts the state of every auxiliary qubit and excludes intermediate measurement and reset.

## Joint estimation

[Ragy, Jarzyna and Demkowicz-Dobrzański](https://arxiv.org/pdf/1608.02634v2), Eq. (15) and its proof, relate the equality of the Holevo and symmetric logarithmic derivative (SLD) bounds to vanishing mean commutators. At maximal mixing the mean of a commutator is zero by cyclicity of the trace. This explains why simultaneous ideal sensitivity is a meaningful benchmark with unrestricted collective measurements. It leaves open which projective basis and which labeling of its outcomes survive bit flips.

[Zhou](https://arxiv.org/pdf/2605.03975v3), Theorem 2 and Eqs. (18)–(20), obtains asymptotically optimal weighted estimation cost under regularity assumptions by a collective random purification channel followed by individual measurements. That channel supplies environmental degrees of freedom. Here all outputs come from a reversible operation on the specified registers. The guarantee is about the local Fisher matrix of the detector record. It does not establish a global estimation risk for an unknown operating point.

## Purity and error bounds

- **Spectral concentration.** [Gour et al.](https://arxiv.org/pdf/1309.6586v2), Sec. VI.C, Lemma 62, Eq. (6.5) and Fig. 9, relate approximate purity extraction to the support needed to carry nearly all probability. They also distinguish the support calculation on a fixed register from optimization after appending arbitrary uniform systems. Here the register size is fixed at each sample size. The readout must retain local sensitivity while using that available space.
- **Score loss.** [Pollard](https://arxiv.org/pdf/1107.3797v2), Theorem 7, gives the conditional expectation formula for the score after taking a statistic. For a randomized detector one may first adjoin its independent randomness. The lost classical Fisher information is the mean conditional variance of the original score. The error-observable formulation of [Zhou, Michalakis and Gefen](https://arxiv.org/pdf/2210.11393v3), Eqs. (14)–(18), gives related quantum estimation background.
- **Product noise.** [Mossel et al.](https://arxiv.org/pdf/math/0410560), Sec. 3.1, Corollary 3.3 and Appendix A, give the two-function reverse Bonami–Beckner inequality on the Boolean cube. It bounds the probability that noisy data from one range of the radial score land in a decision region assigned to the opposite range. A lower bound that survives increasing register size is essential here.
- **Approximate commutation.** [Glebsky](https://arxiv.org/pdf/1002.3082), Theorem 4, treats a fixed number of almost commuting self-adjoint contractions in normalized Hilbert–Schmidt norm. Collective fluctuations normalized by the square root of the sample size can have growing operator norm, so the boundedness hypothesis matters. A commuting approximation alone also leaves the physical bit labels undetermined. At the maximally mixed point the labeling must keep all three scores close to linear functions of the recorded signs to attain the squared-contrast limit.

## Related readout models

[Noisy Readout Depth](https://github.com/GoGoKo699/Noisy-Readout-Depth/blob/3de17f2f6900ab5cefe9c4ed8475d2415781e1d8/science/model.md) optimizes phase sensitivity over supplied probes while charging coherent depth. Its unitary phase imprint leaves a maximally mixed input unchanged. A change in a Bloch component at the origin still changes the state to first order.

[Quantum Reference-Free Readout](https://github.com/GoGoKo699/Quantum-Reference-Free-Readout/blob/6d7bd9f439fe85684842804c8b3d58107158acdd/science/minimax.md) uses copies of the source to estimate a Pauli expectation with unknown detector gain and offset. Its primary cost is the number of copies with one detector report per block. Here the detector law is known, every bit is available once and the objective is to retain the information in all three local directions.
