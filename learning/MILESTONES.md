# Thirty milestones from one spin to a reliable record

The first twelve milestones build the statistical and physical problem. The next eighteen separate the three parts of its solution — finding room, measuring a joint response and testing what survives noise. The [source guide](ANCHOR.md) identifies the review sections. Each project link points to the derivation that uses the idea.

## Background and preliminaries

### M01 · How can an unpolarized spin carry information?

Distinguish a state from its derivative. Changing a population changes the probabilities even at equal populations. This makes the center a meaningful sensing problem.

Starting point · [Review §2.3.3](ANCHOR.md) · [Experiment](../science/model.md)

### M02 · What is being calibrated?

Choose axes at the nominal Bloch vector and keep the apparatus fixed under displacement. A local derivative tests one design across nearby inputs.

Builds on M01 · [Review §2.1](ANCHOR.md) · [Experiment](../science/model.md)

### M03 · What does a bit flip do to a mean?

Compute the reported sign bias by conditioning on the true sign. Each additional independent sign contributes a factor of detector contrast to a parity.

Builds on M01 · [Review §2.1](ANCHOR.md) · [Uniform endpoint](../science/endpoint.md)

### M04 · How does a score measure sensitivity?

Take a derivative of log probability, check its mean vanishes and use its squared norm as information. Scores convert a noisy likelihood into a mean square approximation problem.

Builds on M02, M03 · [Review §2.1](ANCHOR.md) · [Converse](../science/converse.md)

### M05 · Why introduce an operator derivative?

Solve the SLD equation along a chosen axis and recover the classical score for a diagonal family. The same definition covers perturbations of eigenvectors.

Builds on M04 · [Review §2.1](ANCHOR.md) · [Experiment](../science/model.md)

### M06 · What is one unit of local information?

Compute the two transverse and one radial entries for a single qubit. Whitening allows comparisons across directions with different sensitivities.

Builds on M05 · [Review §2.3.3](ANCHOR.md) · [Experiment](../science/model.md)

### M07 · Why does information add on independent copies?

Expand the square of a sum of centered one-site SLDs. Explain why the helper contributes zero. The input metric fixes the full cost of the batch.

Builds on M06 · [Review §2.1](ANCHOR.md) · [Experiment](../science/model.md)

### M08 · Can one basis attain all three single-axis bounds?

Evaluate the expectation of the X–Y commutator and distinguish mean compatibility from exact commutation. The obstruction weakens near zero, motivating a collective basis.

Builds on M05, M07 · [Review §3.1.2](ANCHOR.md) · [Spin basis](../science/spin.md)

### M09 · What can a reversible receiver change?

Separate relabeling, changes of basis and irreversible coarse graining. A unitary preserves dimension, so many likely labels need distinct destinations.

Builds on M03, M07 · [Review §3.1.3](ANCHOR.md) · [Encoding](../science/coding.md)

### M10 · How much space does a distribution occupy?

Contrast average entropy with the count of labels needed for high probability. The latter directly determines a usable prefix length.

Builds on M09 · [Review §2.1](ANCHOR.md) · [Spectral counting](../science/spectrum.md)

### M11 · Why need both magnetization and its Fourier mode?

Explain why a raising step connects neighboring magnetic levels and why measuring the exact level loses transverse response. Unresolved levels permit a phase-sensitive basis inside each interval.

Builds on M08 · [Review §3.1.2](ANCHOR.md) · [Spin basis](../science/spin.md)

### M12 · What would count as ideal recovery?

Combine a fixed apparatus, all outcomes and the least favorable normalized direction into one test. The whole positive matrix deficit must vanish while the encoding stays reversible.

Builds on M04, M07, M08, M09, M10, M11 · [Review §3.1.1–3.1.3](ANCHOR.md) · [Experiment](../science/model.md)

## Narrative and innovation

### M13 · How does spectral weight buy physical bits?

Prove both implications of the counting lemma by dividing probability mass by a density threshold. The chosen prefix must contain enough repetitions even if contrast falls.

Builds on M10, M12 · [Review §2.1](ANCHOR.md) · [Spectral counting](../science/spectrum.md)

### M14 · How much do weakly polarized probes contribute?

Expand the spin log density as a deterministic term plus a centered sign sum and compare their sizes. The mean grows quadratically in the polarization length.

Builds on M06, M13 · [Review §2.3.3](ANCHOR.md) · [Spectral counting](../science/spectrum.md)

### M15 · What can an arbitrary mixed helper contribute?

Control the negative spectral tail and treat bounded and divergent scaled signal budgets separately. This replaces a mean-purity guess by convergence in probability.

Builds on M13, M14 · [Review §2.1](ANCHOR.md) · [Spectral counting](../science/spectrum.md)

### M16 · What must the recorded numbers approximate?

Expand the error functional and minimize it over real outputs for a normalized SLD. Accurate numerical proxies certify a lower bound on information.

Builds on M04, M05, M12 · [Review §2.1](ANCHOR.md) · [Spin basis](../science/spin.md)

### M17 · How wide should a spin window be?

Choose a width growing slowly enough to keep the longitudinal error and the variation of probabilities small. The same basis can preserve the mass concentration from the counting lemma.

Builds on M11, M14 · [Review §2.3.3](ANCHOR.md) · [Spin basis](../science/spin.md)

### M18 · Where does the transverse information go?

Replace the raising step by a cyclic shift with constant amplitude and identify the two Hermitian parts. Both parts share Fourier eigenvectors with the window midpoint.

Builds on M11, M17 · [Review §3.1.3](ANCHOR.md) · [Spin basis](../science/spin.md)

### M19 · Why can cyclic wrap errors be ignored?

Bound the probability of both window endpoints, the variation of the amplitude and the cost of short chains. Together the errors vanish after division by the batch information.

Builds on M17, M18 · [Review §2.1](ANCHOR.md) · [Spin basis](../science/spin.md)

### M20 · What prevents rare scores from dominating?

Bound the fourth moments using transverse spin moments and a standardized binomial variable. Uniform tail control permits clipping without selecting successful shots.

Builds on M16, M19 · [Review §2.1](ANCHOR.md) · [Spin basis](../science/spin.md)

### M21 · How can many labels share a protected answer?

Assign a repeated prefix to each quantized triple and a distinct suffix to each likely label. Completing the injection to a permutation avoids free initialized wires.

Builds on M09, M15, M17 · [Review §3.1.3](ANCHOR.md) · [Encoding](../science/coding.md)

### M22 · Which errors must vanish together?

Balance clipping, grid spacing, atypical mass and digit errors, then use the trace of the positive deficit. One decoder now gives the full matrix guarantee.

Builds on M16, M20, M21 · [Review §3.1.1](ANCHOR.md) · [Encoding](../science/coding.md)

### M23 · Why is one direction enough for necessity?

Reduce a radial input to a classical sign sum followed by squared unitary entries. Doubly stochastic mixing cannot increase the peak density.

Builds on M05, M12 · [Review §2.3.3](ANCHOR.md) · [Converse](../science/converse.md)

### M24 · What does reverse hypercontractivity exclude?

Apply the two-function inequality to a diffuse input and a decision region covering half the uniform cube. It supplies a lower bound on a mistake that survives increasing dimension.

Builds on M03, M23 · [Review §2.1](ANCHOR.md) · [Converse](../science/converse.md)

### M25 · How does a bad spectral tail destroy recovery?

Combine that tail with positive and negative radial intervals and translate sign confusion into squared error. The same condition that permits encoding is necessary for arbitrary controls.

Builds on M15, M16, M24 · [Review §3.1.1](ANCHOR.md) · [Converse](../science/converse.md)

### M26 · How fast can scalar loss fall?

Compare a packing of binary words with the radial lower bound, including the clipping errors. The matching exponential order concerns one direction only.

Builds on M21, M25 · [Review §2.1](ANCHOR.md) · [Examples](../science/examples.md)

### M27 · What survives when no purity is available?

Decompose a centered score into products of signs and find the maximum surviving squared norm. The ceiling is the squared contrast independently of register size.

Builds on M03, M04, M12 · [Review §2.1](ANCHOR.md) · [Uniform endpoint](../science/endpoint.md)

### M28 · Why do the three score coordinates become Gaussian?

Compare normalized traces of exponentials with those of collective Pauli sums and check second moments. A common approximate distribution makes relabeling possible.

Builds on M18, M19, M27 · [Review §3.1.2](ANCHOR.md) · [Uniform endpoint](../science/endpoint.md)

### M29 · Which output labels attain the ceiling?

Match the score list to three normalized sums of disjoint bit groups, controlling unmatched tails. All three scores approach the modes least damaged by flips.

Builds on M09, M27, M28 · [Review §3.1.3](ANCHOR.md) · [Uniform endpoint](../science/endpoint.md)

### M30 · Which resource decides the outcome?

Predict the weak-signal transition and the behavior of an unflagged helper mixture. Separate full recovery from a positive fraction and local sensitivity from global risk. One physical register must carry both the unresolved input labels and a reliable numerical record.

Builds on M22, M25, M26, M29 · [Review §3.1.1–3.1.3](ANCHOR.md) · [Examples](../science/examples.md)
