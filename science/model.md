# When does detector noise cost no local information?

A spin at zero polarization still reveals small changes of its Bloch vector. Its state, however, is completely disordered. A unitary acting on a collection of such spins cannot manufacture a blank register in which to record their collective response. Moving the operating point a small distance from zero can change this conclusion.

## The experiment

Each of $`n`$ independent signal qubits has state

```math
\rho(\mathbf r)=\tfrac12(I+\mathbf r\cdot\boldsymbol\sigma).
```

The known nominal vector $`\mathbf r_n`$ has length $`s=s_n\to0`$. Only the local displacement is unknown. An independent register of $`k=k_n`$ qubits has known state $`\tau_n`$, possibly correlated internally. Its purification is unavailable. The input is the tensor product of the signals and this one register.

Apply one arbitrary unitary on all $`N=n+k`$ qubits. Read each once in the computational basis. Each result flips independently with known probability $`p=p_n`$. Keep the complete record, including failures. There is no intermediate measurement, reset, extra memory qubit or noiseless output. Classical processing after detection is unrestricted. Define

```math
\eta=1-2p,\qquad 0\lt\epsilon\le p\le 1/2
```

for a fixed positive lower bound $`\epsilon`$. All choices can depend on the nominal model and size. Hold the entire apparatus fixed when differentiating. The three directions must use the **same** unitary.

## Measure sensitivity in units of the quantum limit

Rotate the nominal vector to the positive Z axis, choosing any frame at zero. Let $`F`$ be the classical Fisher matrix of the final record in the three Bloch coordinates. For outcome probabilities $`q_y`$ its entries are sums of $`(\partial_i q_y)(\partial_j q_y)/q_y`$. Let $`J`$ be the symmetric logarithmic derivative (SLD) quantum Fisher matrix of the input. In these axes,

```math
J=n\,\mathrm{diag}(1,1,(1-s^2)^{-1}),
\qquad G=J^{-1/2}FJ^{-1/2}.
```

Indeed the one-spin SLDs are $`X,Y,(Z-sI)/(1-s^2)`$, obtained by solving $`2\partial\rho=L\rho+\rho L`$. They add on products and have zero mean. The helper has zero derivative. The SLD bound gives $`0\preceq G\preceq I_3`$. Full recovery means $`G\to I_3`$ in operator norm as $`n\to\infty`$. This is local sensitivity, with neither a prior nor a global risk guarantee.

## The threshold

Include eigenvalues of the helper once per eigenvector. Sample index $`A`$ with probability $`\lambda_A`$ and set

```math
W=\ln(2^k\lambda_A),\qquad R=ns^2.
```

Zero eigenvalues are never sampled. With no helper take $`W=0`$. The sampled index is a mathematical device. The receiver never gets that index as side information.

**Theorem 1.** The following three conditions are equivalent.

1. Some sequence of allowed readouts recovers the full three-dimensional Fisher matrix.
2. The random variable below diverges in probability, meaning it exceeds every fixed bound with probability tending to one.

```math
\boxed{\eta^2(R+W)\ \to\ +\infty\quad\text{in probability}}
```

3. For some integers $`0\le L\le N`$ with $`\eta^2 L\to\infty`$, the largest $`2^{N-L}`$ eigenvalues of the nominal joint input have total weight tending to one.

Condition 3 means that a change of basis can make the first $`L`$ bits all zero with probability tending to one. This counts the original register only. Extracting such bits could destroy the measurement one wanted to make. The [joint basis](spin.md) and [reversible code](coding.md) show why the same space suffices for both tasks. The [converse](converse.md) already holds for the radial component alone. The [spectral calculation](spectrum.md) proves the equivalence of 2 and 3.

| Resource | Condition for full recovery |
|---|---|
| No helper or completely mixed helper | $`\eta^2 n s^2\to\infty`$ |
| $`k`$ clean helper qubits | $`\eta^2(k+n s^2)\to\infty`$ |
| Fixed detector contrast above zero, pure helpers | $`k+n s^2\to\infty`$ |

The constants converting nats to bits disappear in these divergence tests. A mean entropy deficit cannot replace the probability condition.

**Theorem 2.** At zero polarization with a completely mixed or absent helper, every readout satisfies $`G\preceq\eta^2 I_3`$. A single sequence attains $`G\succeq\eta^2(1-o(1)) I_3`$ uniformly in detector contrast. See [the completely mixed endpoint](endpoint.md).

[Reading order](README.md) · [Consequences and finite examples](examples.md)
