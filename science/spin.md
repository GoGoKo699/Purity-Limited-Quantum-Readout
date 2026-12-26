# Measuring three fluctuations in one basis

The Z component is easy to measure in the eigenbasis of the nominal state. The X and Y components only appear in coherences between different magnetizations. We retain a coarse magnetization and measure a Fourier mode within each interval of unresolved magnetizations. This gives three useful numbers per outcome. The interval must be wide in spin steps but narrow on the fluctuation scale.

## An error identity

Write $`\rho_*`$ for the nominal joint state and $`L`$ for any SLD normalized by $`\mathrm{Tr}(\rho_* L^2)=1`$. Suppose the basis is $`|b\rangle`$ and the classical channel from label to report is $`K(y|b)`$. For a real function $`g`$ of the report define

```math
\mathcal E(g)=\sum_{b,y}K(y|b)
\left\|\sqrt{\rho_*}(L-g(y)I)|b\rangle\right\|^2.
```

Expanding yields one minus twice the sum of $`g(y)\partial q_y`$ plus the sum of $`q_y g(y)^2`$. At each positive-probability output the minimizer is the score $`\partial\ln q_y`$. A zero-probability term has zero first derivative and contributes no linear term. Thus the minimum is **one minus the observed Fisher fraction**. This [error formulation](../references/RELATED_WORK.md#purity-and-error-bounds) lets us use any convenient proxy to prove a lower bound on information.

We will construct commuting observables $`D_i`$ with a common basis and small error in the norm $`\|A\|_*^2=\mathrm{Tr}(\rho_* A^\dagger A)`$. In the ideal basis measurement take the eigenvalue of $`D_i`$ as the proxy. Then $`\mathcal E=\|L_i-D_i\|_*^2`$, since the difference is self-adjoint. The same basis must serve every component. Tensor all signal operators below with the helper identity.

## Choose the windows

Write $`J_i=\sum_{\ell=1}^n\sigma_i^{(\ell)}/2`$ for total spin, distinguished by a subscript from the [Fisher matrix](model.md). The normalized SLDs are

```math
L_x=\frac{2J_x}{\sqrt n},\quad
L_y=\frac{2J_y}{\sqrt n},\quad
L_z=\frac{2J_z-nsI}{\sqrt{n(1-s^2)}}.
```

Use the angular momentum basis $`|j,m,\alpha\rangle`$, where $`m=-j,\ldots,j`$ and $`\alpha`$ labels equivalent irreducible copies. The multiplicity is the difference of the dimensions of the magnetization $`j`$ and $`j+1`$ subspaces, since each spin at least $`j+1`$ contributes once to both. This gives

```math
d_j=\binom n{n/2-j}-\binom n{n/2-j-1}
```

with out-of-range coefficients zero. The eigenvalue per vector is

```math
q_m=\left(\frac{1+s}{2}\right)^{n/2+m}
    \left(\frac{1-s}{2}\right)^{n/2-m}.
```

Choose an integer $`w\to\infty`$ with $`w(s+n^{-1/2})\to0`$, for instance the integer part of $`(s+n^{-1/2})^{-1/2}`$ for large sizes. On each chain of fixed $`j,\alpha`$, form consecutive windows of length $`w`$, merging a short final remainder with the last complete window. Chains shorter than $`w`$ form one window. Denote a window by $`B`$, its size by $`h`$ and midpoint by $`m_B`$.

Replace each window by its discrete Fourier basis. The ratio of the largest and smallest $`q_m`$ within it is at most $`\exp(4w\,\mathrm{atanh}(s))=1+o(1)`$, uniformly. Every new basis probability is the average of the old ones in that window. Pair the labels by any within-window bijection and keep the helper in its eigenbasis. The log probabilities change by uniformly $`o(1)`$ on the support, and probabilities of events change by a multiplicative $`1+o(1)`$. Consequently the [counting lemma](spectrum.md) still applies to this measurement distribution whenever the spectral criterion holds.

## A joint approximation

In each window replace $`J_z`$ by $`m_B I`$. Let $`S_B`$ be the cyclic step up in $`m`$ inside the window. The exact raising operator $`J_+=J_x+iJ_y`$ has amplitudes

```math
a_m=\sqrt{(j-m)(j+m+1)}.
```

Replace it by $`V_B=a_{\min B}S_B`$ and replace $`J_-`$ by its adjoint. On short chains set $`V_B=0`$. The real and imaginary Hermitian parts of this normal operator and the scalar midpoint are all diagonal in the chosen Fourier basis. Substitute these three replacements into the SLD formulas to obtain $`D_x,D_y,D_z`$.

The squared longitudinal error is at most $`4w^2/[n(1-s^2)]`$. For the transverse errors take expectations over the original spin eigenlabels. Two identities follow by expanding the spin sums on the product state.

```math
\begin{aligned}
\mathbb E[j(j+1)]&=3n/4+n(n-1)s^2/4,\\
\mathbb E[j(j+1)-m^2]&=n/2.
\end{aligned}
```

In particular $`w\,\mathbb E(j+1)=o(n)`$. For any two steps in one window the squared difference of amplitudes is bounded by the absolute difference of their squares, at most $`Cw(j+1)`$ for a numerical constant $`C`$. This controls the interior errors for raising and lowering, including the one-step shift in the lowering amplitude.

At the upper end the cyclic step wraps, whereas the true raising step leaves the window or vanishes. The analogous error for lowering occurs at the lower end. For either boundary the squared norm of the error is bounded by a constant times

```math
\frac1h\sum_{m\in B}[j(j+1)-m^2]+Cw(j+1).
```

Indeed each squared amplitude differs from the corresponding summand by at most $`j+1`$ and the summands vary by at most $`4w(j+1)`$. In a full window the conditional probability of either endpoint is at most $`(1+o(1))/w`$. The unweighted average in the display is within a factor $`1+o(1)`$ of the probability-weighted one. Short chains cost at most $`O(w^2)`$ in squared spin error. Combining the bounds gives

```math
\|J_+-V\|_*^2+\|J_--V^\dagger\|_*^2
=O(n/w+w\,\mathbb E(j+1)+w^2)=o(n),
```

where $`V`$ denotes the direct sum of the cyclic operators. Taking Hermitian parts and normalizing proves vanishing error for all three SLDs.

## Why rare outcomes can be clipped

Write $`T=j(j+1)-m^2`$. Squared cyclic amplitudes are at most $`2T+Cw(j+1)`$. Moreover,

```math
\mathbb E T^2
=\mathrm{Tr}\big[\rho_*(J_x^2+J_y^2)^2\big]
\le 2\,\mathrm{Tr}\big[\rho_*(J_x^4+J_y^4)\big]
=O(n^2).
```

The inequality follows by squaring the difference of the two squared operators. Each fourth moment is that of a sum of independent unbiased half-spins in the corresponding basis. Also $`w^2\mathbb E(j+1)^2=o(n^2)`$. The normalized transverse proxies therefore have bounded fourth moments. The longitudinal proxy differs from a standardized binomial variable by uniformly $`O(w/\sqrt n)`$. Its fourth moment is bounded as well. These bounds are with respect to the actual ideal basis probabilities.

[Next: Protect the outcomes without an extra register](coding.md) · [Finite spin calculation](../verification/README.md)
