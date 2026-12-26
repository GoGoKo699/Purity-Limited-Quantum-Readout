# The exact penalty at maximal mixing

Suppose the signals and all helpers are completely mixed. The best possible common fraction of ideal sensitivity approaches the squared detector contrast. This remains true when the number of helpers grows arbitrarily fast. The proof explains why optimizing the basis **and the bit labels** matters.

## The uniform distribution gives an upper bound

The ideal string $`B`$ is uniform after every unitary. Let $`f(B)`$ be its score in any direction of unit quantum information. It is the diagonal of the normalized SLD in the chosen basis. It has mean zero and variance at most one by the [error identity](spin.md#an-error-identity). The noisy score is its conditional mean given the report.

Represent bits by signs. The products of signs over subsets form an orthonormal basis under uniform measure. Conditional expectation multiplies the product on a subset of size $`d`$ by $`\eta^d`$, by independence and symmetry. There is no constant component. Squaring and adding the coefficients gives $`G\preceq\eta^2 I_3`$ at every size. Equality in one direction is easy. Measure the corresponding spin component on all signals and sum the signs.

## The challenge of three directions

Measuring one third of the spins on each axis gives only one third of the upper bound in the worst direction. A common basis can do better. Ignore the uniform helpers. Use the [window basis](spin.md) at zero and let $`f_i`$ denote the three ideal scores. In the normalized Hilbert–Schmidt norm, each diagonal score operator $`A_i`$ is the closest operator diagonal in this basis to $`L_i`$. Because the window proxies have vanishing error,

```math
\|A_i-L_i\|_*\to0,\qquad
2^{-n}\mathrm{Tr}(A_i^2)\to1.
```

We need the **joint** distribution of the three diagonal entries on a uniform label. For a fixed real vector $`t`$, the difference of the normalized traces of the exponentials of $`i\,t\cdot A`$ and $`i\,t\cdot L`$ is at most $`\|t\cdot(A-L)\|_*`$. Integrate the derivative of the product of the two unitary exponentials with complementary times and use trace Cauchy–Schwarz. The normalized trace of the second exponential is

```math
\big[\cos(\|t\|/\sqrt n)\big]^n
\to \exp(-\|t\|^2/2).
```

Indeed, different spins commute and a single spin along $`t`$ has eigenvalues $`\pm\|t\|`$ before normalization. Thus the score triples converge in distribution to three independent standard normal variables. Their second moments converge too.

## Relabel once, before noise

Split the $`n`$ output positions into three groups as evenly as possible. For a binary string $`b`$ let $`h_i(b)`$ be the sum of signs in group $`i`$ divided by the square root of its size. Under uniform strings these triples converge to the same Gaussian with the same second moments.

There is a permutation assigning the basis labels to strings with vanishing mean squared distance between the score and the sign-sum triples. Here is a direct matching argument.

1. Choose a large cube and partition it into small boxes with boundaries of zero Gaussian mass. Within each box pair as many entries of the two equally weighted lists as possible.
2. The fraction unmatched inside any fixed box tends to zero by convergence in distribution. Matched squared errors are bounded by the squared box diameter.
3. Pair remaining entries arbitrarily. The error is bounded by twice the sum of their squared norms. Inside the cube this costs vanishing mass times a fixed bound. Outside it the second-moment tails can be made uniformly small for large sizes by weak convergence and convergence of the total second moments.

Take the cube large and the mesh small. The minimum-cost assignment at each size does at least as well as any such pairing. It requires no knowledge of the unknown displacement.

After this permutation the residual scores $`f_i-h_i`$ are centered and have vanishing squared norms. Conditional expectation contracts their norms by at least the factor of attenuation used above, i.e. the output norms are at most $`\eta\|f_i-h_i\|_2`$. Each $`h_i`$ itself is linear in the bits and is multiplied exactly by $`\eta`$. Their Gram matrix is the identity. The noisy score Gram matrix therefore satisfies

```math
\eta^2(1-o(1))I_3\preceq G\preceq\eta^2 I_3 .
```

The error inside the parentheses is independent of contrast. At zero contrast the matrix is exactly zero. This proves [Theorem 2](model.md#the-threshold). The assignment may use an exponentially large classical table at design time. No efficient compilation is claimed.

[Next: Examples and resource implications](examples.md)
