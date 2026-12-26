# From a Fisher matrix to a record the detector can read

## First fix the units

Imagine two possible preparations differing by a tiny change in their Z polarization. A perfect Z detector reports a sign. The probability of the positive sign is $`(1+s)/2`$. At the nominal value $`s`$, the derivative of the log probability of a sign $`z`$ is

```math
\frac{z}{1+sz}=\frac{z-s}{1-s^2}.
```

Its variance is $`1/(1-s^2)`$. The variance grows toward the edge because a small absolute change can strongly affect the probability of the rare sign.

Now use [the review's SLD equation](ANCHOR.md). The derivative in the X direction is $`X/2`$. Substituting $`L=X`$ works because the anticommutator of X and Z vanishes. The Y calculation is identical. The Z operator has the two scores above as eigenvalues. For another check, insert $`\partial_x\rho=X/2`$ in Eq. (31) of the review. The two trace terms contribute one half each. For $`\partial_z\rho=Z/2`$ they contribute one half and $`(1+s^2)/[2(1-s^2)]`$. Summing over independent copies gives the [input matrix](../science/model.md).

## What does the apparatus have to return?

At the origin the X and Y SLDs have commutator $`2iZ`$. Its expectation is zero, but no one-spin basis diagonalizes both. Even a perfect detector on each spin would lose two thirds of the available information per axis if the batch were split equally across three settings.

For a large batch the normalized X and Y sums have commutator $`2i\sum_j Z_j/n`$. Its squared norm averaged in the product state is $`4[s^2+(1-s^2)/n]`$. This tends to zero. The small commutator suggests a joint readout. It does not yet tell us how to perform one.

## A window gives two kinds of information

In a spin sector, a magnetic level tells us the Z sum. A transverse response comes from a step between adjacent levels. Resolving the level exactly destroys the observable phase of such a step. Group several levels together. Within a group of four, for example, the Fourier mode with coefficients proportional to $`(1,i,-1,-i)`$ acquires a definite phase under a cyclic shift. Its phase distinguishes transverse responses. The group midpoint still locates the Z sum.

The actual spin step has varying amplitude and no wrap from the upper endpoint to the lower one. The [spin proof](../science/spin.md#a-joint-approximation) bounds these two costs separately. Growing the width dilutes the false wrap. Keeping the width small compared with the fluctuation scale protects the Z information. Keeping width times polarization small preserves the relative probabilities of the labels within a group.

## Fit an answer and its original label in the same register

Take a toy eight-bit record. If at least 99% of the input mass lies on **four** labels, each likely label can receive a two-bit suffix. The first six bits can then store two binary decisions three times each. Two labels can give the same decisions because the suffix keeps them distinct. Complete the assignment of the other 252 labels to the remaining 252 strings. This is a permutation after the basis change.

At a flip rate of one quarter, three identical bits have majority error $`3(1/4)^2(3/4)+(1/4)^3=5/32`$. There is no flag for the unlikely one percent. The [coding proof](../science/coding.md) charges the error on those labels too, replaces two decisions by a growing grid of three scores and makes every source of loss vanish.

## Try to defeat the argument

A helper register might be extremely pure only half of the time. Would its average entropy deficit tell us how many repetitions we could use on almost every shot? The [unflagged mixture](../science/examples.md#why-the-average-entropy-can-mislead) shows why the answer is no.

A more subtle objection is that the receiver could avoid explicit repetitions and exploit every weak correlation in the record. The [converse](../science/converse.md) tests all such receivers at once. It chooses two separated ranges of the radial score. When the input is too diffuse, detector noise forces a positive chance of assigning the wrong sign to one range. Every such mistake costs a definite amount of Fisher information.

At zero polarization without any pure space the last question changes. How much can still be recovered? The [endpoint proof](../science/endpoint.md) matches the three collective responses to three linear sums of recorded signs. The code used when there is abundant space is unnecessary for attaining this smaller fraction.

[Milestone map](MILESTONES.md) · [Run the finite checks](../verification/README.md)
