# Protecting a score without erasing the original label

The [spin measurement](spin.md) supplies a basis of the original register and three real numbers attached to each basis vector. Imagine for the moment that we could read the basis label perfectly. These three numbers would reproduce the normalized SLDs with vanishing mean square error. The actual problem is to report the numbers through noisy detectors.

## Make a reversible assignment

The [counting lemma](spectrum.md) gives a set $`T`$ of at most $`2^{N-L}`$ likely labels. Its outside probability $`\delta`$ vanishes and $`Q=\eta^2 L\to\infty`$. One finite prescription is to take the largest integer $`j\ge1`$ for which the labels with log density at least $`j/\eta^2`$ have total mass at least $`1-1/(j+1)`$. Set $`L=\lfloor j/(\eta^2\ln 2)\rfloor`$ and use that set. The prescription eventually succeeds and $`j`$ diverges. Arbitrary readout at the finitely many exceptions does not affect the limit.

1. Fix a clipping level $`M\ge1`$ and round each clipped coordinate to a grid on $`[-M,M]`$ of mesh at most $`1/M`$. Use $`b=3\lceil\log_2(2\lceil M^2\rceil+1)\rceil`$ binary digits for the triple.
2. Encode each digit into $`\lfloor L/b\rfloor`$ consecutive copies in the prefix of length $`L`$. Pad unused positions deterministically. For each label in $`T`$ assign a distinct suffix of length $`N-L`$. Even the largest possible bin fits. Assign the remaining basis labels bijectively to the unused strings in any fixed order.
3. Map each basis vector to its assigned computational string. This is a unitary because it maps one orthonormal basis bijectively onto another. The prescription describes a **single change of basis**, with no physical measurement of membership in $`T`$.
4. Measure the register and take majorities on the noisy digit groups. Break ties by a fixed rule. Decode unused words to the zero vector. Always report a bounded triple. Keep the full record for the Fisher calculation.

On a likely input the chance that any digit fails is at most

```math
e_b=b\exp\!\left[-\tfrac12\eta^2
\lfloor L/b\rfloor\right]
```

by the independent bounded-sign tail bound and a union bound. The contrast enters quadratically because a sum of $`t`$ noisy signs has mean magnitude $`t\eta`$ and fluctuations at most of order $`\sqrt t`$.

## Control all errors in one experiment

Here $`B`$ denotes the complete ideal basis label, including the spin sector, multiplicity, window, Fourier frequency and helper eigenlabel. For each proxy eigenvalue $`D_i(B)`$ and reported coordinate $`g_i(Y)`$, compare first to the clipped value, then to its grid point, then to the decoded result. The uniform fourth moment from [the spin proof](spin.md#why-rare-outcomes-can-be-clipped) bounds the expected squared clipping loss by $`C/M^2`$. Quantization costs at most $`1/M^2`$. On atypical labels or erroneous digit decisions, the two bounded versions differ by at most $`2M`$. Therefore

```math
\mathbb E[(D_i(B)-g_i(Y))^2]
\le C'[M^{-2}+M^2(\delta+e_b)].
```

For example take $`M=\max(1,\min(Q^{1/8},\delta^{-1/8}))`$, interpreting the second argument of the minimum as infinite if the tail vanishes. Then $`b=O(\log(2+Q))`$, $`M\to\infty`$, and every term tends to zero. No relative rate of decay for the two error sources is needed.

Insert the returned proxy into the [error identity](spin.md#an-error-identity) and split the difference at $`D_i`$. This gives

```math
1-G_{ii}\le 2\|L_i-D_i\|_*^2
+2\,\mathbb E[(D_i(B)-g_i(Y))^2].
```

The right side vanishes for each coordinate. The positive semidefinite deficit has norm at most its trace, so one unitary recovers the full matrix. This proves sufficiency in [Theorem 1](model.md#the-threshold). It counts every probe, including those supplying space for the code. Conditioning on a successful compression would instead introduce a parameter-dependent selection event.

## Resource accounting

The design consumes one batch of $`n`$ probes and the supplied $`k`$ helpers. It requires a nominal state, a classical description of the helper eigenbasis and eigenvalues, and the detector contrast. There are $`N`$ terminal reports and no additional quantum systems. Reading the repetition prefix takes linear classical time in its length. The full likelihood may be more expensive to compute.

An explicit finite, potentially exponential implementation can enumerate all labels, build the basis-change matrix and eliminate entries by two-level rotations. At most $`2^N(2^N-1)/2`$ eliminations and diagonal phases suffice by triangularization. Each two-level operation can use a path of basis transpositions between strings differing one bit at a time and a multiply controlled one-qubit gate, followed by reversal of the path. Such controlled gates admit ancilla-free implementations, for example by diagonalizing the one-qubit action and expanding the control projector into products of Z operators, each implemented as a parity rotation by CNOTs and a one-qubit phase. No free data lookup, extra initialized wires or polynomial gate bound is assumed.

[Next: Why better preprocessing cannot beat the threshold](converse.md)
