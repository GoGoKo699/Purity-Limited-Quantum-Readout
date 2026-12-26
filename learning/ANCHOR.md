# Source guide

Use Jing Liu, Haidong Yuan, Xiao-Ming Lu and Xiaoguang Wang, [*Quantum Fisher information matrix and multiparameter estimation*](https://arxiv.org/abs/1907.08037v3), arXiv:1907.08037v3, 10 December 2019. The page numbers below refer to the [author PDF](https://arxiv.org/pdf/1907.08037v3).

| Read | What to take away | Where it enters |
|---|---|---|
| [§2.1, p. 4](https://arxiv.org/pdf/1907.08037v3#page=4), Eqs. (1)–(3) | How a local derivative becomes a Hermitian operator, and how two such operators define a metric | [Normalization](../science/model.md#measure-sensitivity-in-units-of-the-quantum-limit) |
| [§2.3.3, pp. 11–12](https://arxiv.org/pdf/1907.08037v3#page=11), Theorem 2.6, Eq. (31) | A basis-independent check of the mixed-qubit metric, useful even at equal eigenvalues | [Worked derivation](BRIDGE.md#first-fix-the-units) |
| [§3.1.1–3.1.3, pp. 23–27](https://arxiv.org/pdf/1907.08037v3#page=23), especially Eq. (106) | The difference between a precision bound, compatibility in expectation and constructing a measurement | [Common basis](../science/spin.md) and [detector limit](../science/converse.md) |

The review uses **F** for the quantum matrix. The project uses **J** for that matrix, **F** for the classical matrix of the recorded data, and **G** for the latter in units of the former. Subscripts on the spin operators distinguish them from the matrix J. Our sample size counts the qubits in one collective measurement. A repeated run would consume another entire batch.

Equation (106) concerns a mean commutator. At the center it can vanish even though the Pauli operators do not commute. It gives no prescription for assigning measurement outcomes to a finite register with bit errors. The [bridge](BRIDGE.md) develops that missing step. The [research references](../references/RELATED_WORK.md) credit the more specialized ingredients behind the proof.

[Learning path](README.md) · [Milestones](MILESTONES.md)
