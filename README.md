# Purity-limited quantum readout

**When can a noisy detector recover all three components of a nearly unpolarized spin ensemble as sensitively as an ideal measurement?**

Suppose each detector flips its bit one time in four. With completely mixed spins and no clean helpers, even the best joint readout retains at most **one quarter** of the ideal local Fisher information. One apparatus approaches that fraction on all three axes at once.

Now give each of $`n`$ spins a polarization of length $`n^{-1/3}`$. The polarization of each spin still vanishes, yet a reversible readout can recover **asymptotically all** the local information, with the same faulty detectors and no helpers. The small bias leaves enough space in the register to protect a numerical record.

## The threshold

The source supplies independent copies of a qubit at a known nominal Bloch vector of length $`s\to0`$. We estimate small changes in all three coordinates. One joint unitary acts before detection. Every output is measured once with independent flip probability $`p`$, bounded away from zero and at most one half. There are no resets or intermediate measurements.

With $`k`$ clean helper qubits, full recovery is possible **if and only if**

```math
\boxed{(1-2p)^2(k+ns^2)\to\infty.}
```

| Setting | Consequence |
|---|---|
| No helpers, fixed $`0\lt p\lt1/2`$ | Polarization must exceed the inverse square root scale by a factor tending to infinity. |
| Completely mixed source, clean helpers | The number of helpers times the squared detector contrast must diverge. |
| Arbitrary mixed helper register | The usable space must be large with probability approaching one. [Average entropy can mislead.](science/examples.md#why-the-average-entropy-can-mislead) |

The [full theorem](science/model.md#the-threshold) states the exact spectral condition. The result is about the Fisher matrix of a locally calibrated experiment. It assumes ideal global control and makes no claim of efficient gate depth or global tomography risk.

## How the readout works

1. Resolve total spin. Group neighboring magnetization levels and take a Fourier basis inside each group. The group midpoint tracks the longitudinal fluctuation while the Fourier phase tracks the two transverse components.
2. Round the three responses to a grid. Give each likely basis label a string whose first bits repeat the answer and whose remaining bits distinguish the label. Complete the assignment to a unitary on the supplied register.
3. Measure once and decode the repeated bits by majority. The proof charges the unlikely labels and every decoding error.

The construction exploits the space left by [spectral concentration](science/spectrum.md). The [converse](science/converse.md) covers every allowed unitary, including ones using entirely different encodings.

## Reading routes

| Question | Start here |
|---|---|
| Which assumptions and limits matter? | [Model and statements](science/model.md) · [Scientific map](science/README.md) |
| How can one basis measure three fluctuations? | [Spin windows](science/spin.md) · [Reversible code](science/coding.md) |
| What remains at exactly zero polarization? | [Optimal common fraction](science/endpoint.md) |
| Can one helper already help? | [Two-bit optimum and scalar loss rate](science/examples.md) |
| What does earlier preprocessing theory establish? | [Related work](references/RELATED_WORK.md) · [Bibliography](references/references.bib) |
| How can I learn the argument? | [Learning path](learning/README.md) · [Thirty milestones](learning/MILESTONES.md) · [Worked bridge](learning/BRIDGE.md) |

## Reproduce the finite checks

From the repository root with Python 3.12, run

```bash
python -m pip install -r verification/requirements.txt
python verification/check_readout.py
```

The [verification guide](verification/README.md) gives the expected exact fractions, a six-spin density-matrix check with noisy detection, and larger noiseless spin-sector calculations. The limiting statements rely on the proofs.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
