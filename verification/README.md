# Finite checks of the readout

Run these commands from the repository root in a Python 3.12 environment. The [script](check_readout.py) uses no random samples or external data. Leave Python assertions enabled.

```bash
python -m pip install -r verification/requirements.txt
python verification/check_readout.py
```

The checks use a nominal Bloch vector pointing along Z. They report Fisher information in coordinates where the full quantum Fisher matrix is the identity. For a center of length `r`, the X and Y derivatives have scale `1/√n`, and the Z derivative has scale `√(1−r²)/√n`. An information eigenvalue of one means no loss in that direction.

## One helper

The input is a single spin with vanishing Z polarization. The auxiliary spin has state `s|0⟩⟨0| + (1−s)I/2`. The script enumerates all 24 two-bit permutations using exact rational arithmetic at three flip probabilities and three helper polarizations. A CNOT from the input to the helper achieves the largest information in each test. The gain over reading the input directly is `η²s²(1−η²)²/(1−s²η⁴)`, where `η = 1−2p`.

At flip probability 1/4 the exact values are 1/4 with a maximally mixed helper, 2/5 with a pure helper and 2/7 with an equal mixture of those helper preparations. The last experiment has no flag identifying which preparation occurred. An apparatus that also disclosed the preparation label would give 13/40.

## Six spins with and without a protected prefix

The script constructs the spin basis in the 64-dimensional computational space. It finds highest-weight vectors as kernels of the collective raising operator at fixed magnetization, applies the lowering operator and Fourier transforms within windows. It checks orthonormality and compares derivatives of the product density matrix with centered differences of the final observed probabilities. The differences use a normalized step of `1e−5`, absolute tolerance `2e−11` and relative tolerance `1e−7`.

The protected readout begins with nine additional pure qubits. Each of three groups of three stores the sign of one ideal score, with a fixed tie rule. A reversible controlled XOR writes this prefix while keeping the six-bit basis label. The sign table stays fixed during differentiation. The simulation sums the full classical likelihood over every detector error pattern by applying independent two-outcome channels. Each output, including every helper, has flip probability 0.2.

| Center length | Minimum ideal eigenvalue | Six noisy bits | Fifteen noisy bits |
|---:|---:|---:|---:|
| 0 | 0.218750 | 0.022214 | 0.082608 |
| 0.2 | 0.278693 | 0.032156 | 0.137692 |

The script checks the complete matrix inequalities between these three measurements. This sign code is a finite illustration. Recovering all information in the limit requires finer score resolution.

## Larger spin sectors

An independent calculation uses only sector weights and the matrix elements connecting neighboring magnetizations. For even `n`, the window width is `max(3, round(n^0.25))`. A short final interval joins its predecessor. Each transverse score uses only spin steps whose two ends lie inside a single window. The mean of the squared cosine or sine over a nontrivial Fourier window is 1/2. At six spins this sector calculation agrees with the full ideal matrix to absolute tolerance `1e−12`.

The table gives the **noiseless** information of this basis. The two transverse entries agree. The second center decreases with size as `n^(−3/8)`.

| Spins | X and Y at zero | Z at zero | X and Y at shrinking center | Z at shrinking center |
|---:|---:|---:|---:|---:|
| 60 | 0.477672 | 0.935938 | 0.536854 | 0.928259 |
| 600 | 0.645091 | 0.982946 | 0.665604 | 0.977484 |
| 6,000 | 0.789406 | 0.994759 | 0.785128 | 0.992400 |
| 60,000 | 0.877983 | 0.998418 | 0.866066 | 0.997562 |

For speed the numerical sum stops at spin `nr/2 + 6√n` or the largest physical spin, whichever is smaller. The retained probability must agree with one to within `2e−9` without renormalization. Windows below mass `1e−200` are skipped in the information sum. The asymptotic conclusions require the analytic bounds.
