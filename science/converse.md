# Why arbitrary unitaries face the same purity requirement

A joint readout must work along the nominal Z axis. Along this one direction the input is diagonal in a fixed basis for all small displacements. Every unitary, followed by computational measurement, therefore acts on its eigenlabel distribution through the matrix of squared moduli of the unitary entries. Its row and column sums are one. The detector then adds independent bit flips.

This observation does not restrict how the unitary could process transverse information. It identifies one necessary test of every proposed joint measurement.

## A detector cannot separate two diffuse populations

Write $`\mu`$ for the uniform law on the register's binary cube. Suppose the ideal string has density $`f`$ relative to $`\mu`$, with $`0\le f\le H`$ and mean one. If $`B`$ is any set of reports of uniform mass at least half, then

```math
\Pr_f(Y\in B)\ge c_\epsilon
\exp[-C_\epsilon\eta^2\ln H].
```

Here and below constants are positive and independent of the cube dimension. To see this, under a uniform ideal string $`X`$ the pair $`X,Y`$ consists of independent coordinate pairs of correlated signs, each with correlation $`\eta`$. Use the [two-function reverse Bonami–Beckner inequality](../references/RELATED_WORK.md#purity-and-error-bounds) with

```math
b=\frac{1-(1-2\epsilon)^2}{2},\qquad
a=1-\frac{\eta^2}{1-b}.
```

For $`\eta\gt0`$ these exponents are in $`(0,1)`$ and $`a`$ is bounded away from zero. The correlation equals $`\sqrt{(1-a)(1-b)}`$. Consequently

```math
\mathbb E[f(X)\mathbf 1_B(Y)]
\ge (\mathbb E f^a)^{1/a}\mu(B)^{1/b}
\ge H^{-(1-a)/a}2^{-1/b}.
```

The last inequality uses $`f^a\ge fH^{a-1}`$. This proves the bound. At zero contrast the output is uniform directly.

## An unavoidable radial error

The normalized ideal radial score is the [standardized sign sum](spectrum.md#product-probes-and-an-arbitrary-helper) $`Z_n`$. Its variance is one. Differentiating the finite mixture gives the output score $`\mathbb E[Z_n\mid Y]`$. For any apparatus its loss is exactly

```math
1-G_{zz}=\min_g\mathbb E[(Z_n-g(Y))^2].
```

Suppose condition 2 of [Theorem 1](model.md#the-threshold) fails. On a subsequence there are constants $`K\ge0`$ and $`\delta\gt0`$ with

```math
\Pr[\eta^2(R+W)\le K]\ge\delta .
```

If contrast is zero infinitely often, recovery is already impossible. Otherwise work on the positive-contrast subsequence. Exclude helper labels with $`W\lt-t`$ for a fixed $`t`$ with $`e^{-t}\le\delta/2`$. The remaining event has mass at least $`\delta/2`$ and forces $`\eta^2R\le K+t`$.

Independently require the radial score to lie in one of the two intervals $`[1,2]`$ or $`[-2,-1]`$. Each has probability bounded below for all large $`n`$ by the central limit theorem for the bounded standardized summands, since $`s\to0`$. Both joint events thus have probability at least some $`c_0\gt0`$.

On each event the joint log density against uniform is bounded above by

```math
W+B_n\le W+R+4\sqrt R
\le K/\eta^2+4\sqrt R .
```

Conditioning costs at most $`\ln(1/c_0)`$ in log density. The doubly stochastic map cannot increase a maximum. Both conditional laws of the ideal detector string therefore satisfy the diffuse-population bound with $`\eta^2\ln H`$ uniformly bounded.

For any estimator, one of the two report sets $`g\ge0`$ and $`g\lt0`$ has uniform mass at least half. Use the bound on that set for the **opposite** input interval. A wrong sign costs at least one in squared error. Multiplying by $`c_0`$ proves a positive lower bound independent of the estimator, the unitary and the position on the subsequence. Thus the radial information cannot tend to one. Together with the [construction](coding.md), this proves necessity and sufficiency.

The conditioning in this proof only partitions the risk at the nominal point. The apparatus receives neither a sign nor a label flag.

## A quantitative consequence for pure helpers

When all helpers are clean, use the same two intervals without any helper restriction. Now $`\ln H\le k\ln 2+R+4\sqrt R+O(1)`$. In particular, writing $`A=\eta^2(k+R)`$,

```math
1-G_{zz}\ge c_\epsilon e^{-C_\epsilon A}.
```

[Scalar coding](examples.md#how-fast-can-the-radial-loss-fall) gives the matching exponential order for the radial problem. The result concerns one direction. The joint measurement also pays for resolving incompatible spin components.

[Next: The completely mixed endpoint](endpoint.md)
