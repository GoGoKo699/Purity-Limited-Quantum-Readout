# What changes as purity increases?

## The transition is visible without extra qubits

Fix a nontrivial detector, for example $`p=1/4`$. Without helpers, polarization $`s=n^{-1/3}`$ is enough for full recovery because $`ns^2=n^{1/3}`$ diverges. At $`s=c/\sqrt n`$ with fixed $`c`$, a nonzero loss remains. At exactly zero the [optimal common fraction](endpoint.md) tends to one quarter.

As the detector becomes less reliable, the criterion changes. For $`\eta=n^{-1/6}`$ the same polarization $`n^{-1/3}`$ gives $`\eta^2ns^2=1`$ and cannot suffice. A pure register of size $`k`$ at zero polarization must satisfy $`k/n^{1/3}\to\infty`$ in this example.

## Why the average entropy can mislead

At zero polarization supply the unflagged helper

```math
\tau=(1-u)|0^k\rangle\langle0^k|+u I/2^k .
```

For $`u=1/2`$ its entropy in bits is at most $`1+k/2`$ by adjoining a classical preparation flag. Its mean entropy deficit diverges. Yet half the input is completely mixed. Fisher information is convex in a mixture with parameter-independent weights, as can be seen by first disclosing the flag and then forgetting it. The [uniform-input bound](endpoint.md) implies

```math
G\preceq \tfrac12(1+\eta^2)I_3 .
```

At fixed $`p=1/4`$ this is at most five eighths, regardless of the number of helpers. In contrast, for $`u=1/k`$ the register still has full rank but the largest eigenvalue tends to one. It suffices at every fixed $`0\lt p\lt1/2`$ by the spectral criterion. Ordinary rank and mean entropy each miss one of these cases.

## A two-bit optimum

Consider only the radial signal of one initially unpolarized qubit with a helper of known Z bias $`t`$. Write their signs as $`X,H`$. An arbitrary unitary induces a doubly stochastic population map. It is a convex combination of permutations by the Birkhoff theorem, so convexity of Fisher information makes some permutation optimal.

Each output sign is balanced on the four input strings. The only balanced functions are the three signs $`X,H,XH`$ and their negatives. Output flips and swaps do not affect the information. Thus there are three cases. Put $`a=\eta^2`$.

| Two ideal output signs | Radial Fisher information at zero |
|---|---|
| $`X,H`$ | $`a`$ |
| $`X,XH`$ | $`a(1+t^2-2at^2)/(1-a^2 t^2)`$ |
| $`H,XH`$ | $`a(t^2+a-2at^2)/(1-at^2)`$ |

For example, in the middle row the probability of reported signs $`y,z`$ at signal bias $`v`$ is $`[1+\eta v(y+tz)+at yz]/4`$. In the last row it is $`[1+\eta ty+\eta tvz+av yz]/4`$. Differentiation and summation give the table. The last row is at most the first. The middle row exceeds the first by $`at^2(1-a)^2/(1-a^2t^2)`$ when $`at^2\gt0`$. A CNOT is optimal.

At flip probability one quarter the optima for a uniform, pure and half-polarized helper are respectively $`1/4,2/5,2/7`$. Averaging the first two answers gives $`13/40`$, the experiment with a disclosed flag. The [exact enumeration](../verification/README.md#one-helper) makes the distinction testable.

## How fast can the radial loss fall?

For clean helpers let $`A=\eta^2(k+ns^2)`$. In the scalar radial model, for all sufficiently large $`n`$ and $`s\le1/2`$, the optimal loss satisfies

```math
c_\epsilon e^{-C_\epsilon A}
\le 1-\sup_U G_{zz}
\le C e^{-c A}
```

for positive constants. The [converse](converse.md#a-quantitative-consequence-for-pure-helpers) gives the left side. Here is a matching construction in exponential order.

If $`k\ge ns^2`$, use all signal strings with the clean helper string, and take $`L=k`$. Otherwise use signal strings with sum of signs at least $`ns/2`$ and with the helpers clean. Hoeffding's inequality bounds both the excluded input probability and the **uniform signal fraction included** by $`e^{-ns^2/8}`$. Thus in this case take $`L=k+\lfloor ns^2/(8\ln 2)\rfloor`$. In either case, for large $`A`$, $`Q=\eta^2 L`$ is at least a constant times $`A`$. The set fits into $`2^{N-L}`$ labels, and its outside mass is at most $`e^{-cA}`$.

Clip the standardized radial score to $`[-\sqrt Q,\sqrt Q]`$ and use $`M=\lceil e^{Q/64}\rceil`$ equally spaced grid points. Hoeffding gives sub-Gaussian tails uniformly for $`s\le1/2`$. Integrating the tails bounds squared clipping loss by $`C e^{-cQ}`$, and rounding costs at most $`Q/(M-1)^2`$.

Choose $`M`$ binary words of length $`L`$ separated by Hamming distance at least $`L/4`$. Such a code exists for large $`Q`$ because a random pair violates this distance with probability at most $`e^{-L/8}`$ and the union bound over pairs is below one. Use the [reversible suffix assignment](coding.md#make-a-reversible-assignment). For any competing word at distance $`d`$, nearest-word decoding can prefer it only if at least half of those differing bits flip. This costs probability at most $`e^{-\eta^2d/2}`$. The union bound is at most $`M e^{-Q/8}`$. Errors or atypical inputs cost at most $`4Q`$ in squared error between clipped answers. Absorb polynomial factors into the exponent. For bounded $`A`$ enlarge the prefactor. The radial score identity gives the claim.

This scalar estimate does not set the rate of simultaneous recovery. The exact joint optimum for a finite positive limiting budget and the gate cost of efficient encoders remain open here.

[Return to the scientific map](README.md)
