# Counting the space for a reliable record

Start with a distribution $`P`$ on $`2^N`$ labels. Under a draw $`B\sim P`$, let $`D=\ln(2^N P(B))`$. Large positive values mean that the likely labels occupy only a small part of the register. All logarithms below are natural except for explicit base-two logarithms.

## A counting lemma

The condition $`\eta^2 D\to+\infty`$ in probability is equivalent to the existence of a set carrying probability tending to one, of size at most $`2^{N-L}`$, with $`\eta^2L\to\infty`$.

For the forward implication choose deterministic cutoffs $`u_n\to\infty`$ sufficiently slowly that the event $`\eta^2 D\ge u_n`$ has probability tending to one. For example, increase the integer cutoff to $`j`$ only once the tail probability below it stays under $`1/j`$. Contrast must eventually be positive. On that event each label costs at least $`2^{-N}\exp(u_n/\eta^2)`$ probability. Take $`L=\lfloor u_n/(\eta^2\ln 2)\rfloor`$. Conversely, inside any such set, labels with $`D\le L(\ln 2)/2`$ carry total probability at most $`2^{-L/2}`$. Add the vanishing outside mass.

For a quantum state the greatest mass of any subspace of dimension $`m`$ equals the sum of its largest $`m`$ eigenvalues. Indeed the diagonal of the projector in an eigenbasis lies between zero and one and sums to $`m`$. Put the largest weights first. A permutation of that basis can put this subspace under a prefix of zeros when $`m=2^{N-L}`$. This is the fixed-register form of [approximate purity concentration](../references/RELATED_WORK.md#purity-and-error-bounds).

## Product probes and an arbitrary helper

Draw independent signs $`z_i`$ with probabilities $`(1+s z_i)/2`$ and an independent eigenlabel of the helper. In the eigenbasis of the joint state, $`D=W+B_n`$, where

```math
\begin{aligned}
B_n&=\sum_i\ln(1+s z_i)\\
&=n d(s)+\mathrm{atanh}(s)\sqrt{n(1-s^2)}\,Z_n,\\
Z_n&=\frac{\sum_i(z_i-s)}{\sqrt{n(1-s^2)}},\\
d(s)&=\tfrac12[(1+s)\ln(1+s)+(1-s)\ln(1-s)].
\end{aligned}
```

Here $`Z_n`$ has mean zero and variance one. For $`0\le s\le 1/2`$, integrating $`d'(s)=\mathrm{atanh}(s)`$ bounds $`n d(s)`$ between $`R/2`$ and $`R`$, and the variance of $`B_n`$ is at most $`4R`$. The negative tail of $`W`$ obeys $`\Pr(W\lt-t)\le e^{-t}`$ for $`t\ge0`$ by counting at most $`2^k`$ labels.

These estimates show that $`\eta^2 D`$ and $`\eta^2(R+W)`$ diverge in probability together. For clarity, take any subsequence and refine it so that $`\eta^2 R`$ either stays bounded or tends to infinity.

- In the bounded case their difference is bounded in probability, by the displayed mean and variance bounds.
- In the diverging case $`B_n\ge R/4`$ with probability tending to one, by Chebyshev's inequality. The negative tail of the helper cannot offset either signal term with appreciable probability.

Every subsequence admits such a refinement, proving the equivalence without a fixed order of limits. For a pure helper $`W=k\ln 2`$ almost surely. For a uniform helper it vanishes.

This proves conditions 2 and 3 equivalent in [Theorem 1](model.md#the-threshold). The remaining difficulty is to achieve the same concentration in a basis that also measures the transverse components.

[Next: Construct a joint spin measurement](spin.md)
