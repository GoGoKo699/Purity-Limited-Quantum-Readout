"""Finite checks for reversible noisy spin readout. Run with Python 3.12."""

from fractions import Fraction
from itertools import permutations, product
from math import prod

import numpy as np
from numpy.testing import assert_allclose
from scipy.special import gammaln


def check_helper():
    """Enumerate every two-bit reversible encoding and evaluate the full record."""
    words = list(product((0, 1), repeat=2))
    cnot = [(x, x ^ helper) for x, helper in words]

    def info(mapping, clean, p):
        total = 0
        for y in words:
            probability = derivative = 0
            for (x, helper), output in zip(words, mapping):
                weight = (1 - clean) / 2 + clean * (helper == 0)
                mass = weight * prod(1 - p if a == b else p for a, b in zip(y, output)) / 2
                probability += mass
                derivative += (-1) ** x * mass
            total += derivative**2 / probability
        return total

    results = []
    for p in (Fraction(1, 4), Fraction(1, 9), Fraction(3, 8)):
        eta = 1 - 2 * p
        for s in (Fraction(0), Fraction(1), Fraction(1, 2)):
            optimum = max(info(g, s, p) for g in permutations(words))
            gain = eta**2 * s**2 * (1 - eta**2)**2 / (1 - s**2 * eta**4)
            assert optimum == info(cnot, s, p) == eta**2 + gain
            if p == Fraction(1, 4):
                results.append(optimum)
    assert results == [Fraction(1, 4), Fraction(2, 5), Fraction(2, 7)]
    print("CNOT, mixed / pure / half-mixture:", *results)


def intervals(j, n):
    """Even n only. Merge a short last window into its predecessor."""
    w = max(3, round(n**0.25))
    starts = np.arange(0, 2 * j + 1, w)
    if len(starts) > 1 and 2 * j + 1 - starts[-1] < w:
        starts = starts[:-1]
    return starts, np.diff(np.append(starts, 2 * j + 1))


def spin_information(n, r):
    """Diagonal normalized FI at (0,0,r), summed over spin sectors."""
    assert n % 2 == 0 and 0 <= r < 1
    total = 0.0
    info = np.zeros(3)
    # Above this point the omitted spin probability is negligible for the
    # examples here. Check the total mass explicitly rather than renormalizing.
    last = min(n // 2, int(n * r / 2 + 6 * np.sqrt(n)))
    for j in range(last + 1):
        m = np.arange(-j, j + 1, dtype=float)
        log_mult = (
            gammaln(n + 1) - gammaln(n // 2 - j + 1) - gammaln(n // 2 + j + 1)
            + np.log((2 * j + 1) / (n // 2 + j + 1))
        )
        q = np.exp(log_mult - n * np.log(2)
                   + (n / 2 + m) * np.log1p(r) + (n / 2 - m) * np.log1p(-r))
        starts, widths = intervals(j, n)
        weight = np.add.reduceat(q, starts)
        total += weight.sum()
        z = np.add.reduceat(q * (2 * m - n * r), starts) / np.sqrt(n * (1 - r**2))
        pairs = (q + np.roll(q, -1)) * np.sqrt((j - m) * (j + m + 1))
        pairs[starts + widths - 1] = 0  # no physical spin step across a window edge
        a = np.add.reduceat(pairs, starts) / np.sqrt(n)
        # Every nontrivial window here has width >= 3. Average cos² and sin²
        # over its Fourier labels. Ignore only numerically negligible masses.
        keep = weight > 1e-200
        transverse = np.sum((a[keep] / weight[keep]) * a[keep]) / 2
        info += (transverse, transverse, np.sum((z[keep] / weight[keep]) * z[keep]))
    assert_allclose(total, 1, atol=2e-9, rtol=0)
    assert np.all((info >= 0) & (info <= 1 + 2e-9))
    return info


def tensor(factors):
    result = np.ones((1, 1))
    for a in factors:
        result = np.kron(result, a)
    return result


def dense_basis(n):
    """Build spin ladders from kernels of J+ in the computational basis."""
    dim = 2**n
    raising = np.array([[0, 1], [0, 0]])
    jp = sum(tensor([np.eye(2)] * i + [raising] + [np.eye(2)] * (n - i - 1))
             for i in range(n))
    magnetization = np.array([n // 2 - b.bit_count() for b in range(dim)])
    columns = []
    for j in range(n // 2 + 1):
        indices = np.flatnonzero(magnetization == j)
        _, singular, vh = np.linalg.svd(jp[:, indices], full_matrices=False)
        highest = np.eye(dim)[:, indices] @ vh[singular < 1e-10].T
        starts, widths = intervals(j, n)
        for v in highest.T:
            chain = [v]
            for m in range(j, -j, -1):
                chain.append(jp.T @ chain[-1] / np.sqrt((j + m) * (j - m + 1)))
            states = np.stack(chain[::-1], axis=1)
            for start, size in zip(starts, widths):
                block = states[:, start:start + size]
                columns.append(np.fft.ifft(block, axis=1, norm="ortho"))
    basis = np.hstack(columns)
    assert_allclose(basis.conj().T @ basis, np.eye(dim), atol=1e-12, rtol=0)
    return basis


def records(basis, r, p, copies):
    """Return probabilities and normalized derivatives, plus a raw reevaluator."""
    dim = len(basis)
    n = dim.bit_length() - 1
    pauli = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    center = np.array([0., 0., r])
    scale = np.array([1., 1., np.sqrt(1 - r**2)]) / np.sqrt(n)

    def state(point):
        return (np.eye(2) + np.tensordot(point, pauli, axes=1)) / 2

    def diagonal(matrix):
        return np.diag(basis.conj().T @ matrix @ basis).real

    rho = state(center)
    terms = [diagonal(tensor([rho] * n))]
    for tangent in pauli * scale[:, None, None] / 2:
        derivative = sum(tensor([rho] * i + [tangent] + [rho] * (n - i - 1))
                         for i in range(n))
        terms.append(diagonal(derivative))
    raw = np.column_stack(terms)

    # Use one string per label, with its original index as a reversible suffix.
    # Compute the sign code once at the operating point and freeze it.
    prefix = np.zeros(dim, dtype=int)
    for component in raw[:, 1:].T:
        for _ in range(copies):
            prefix = 2 * prefix + (component > 1e-12)
    locations = prefix * dim + np.arange(dim)

    def detect(values):
        mass = np.zeros((dim << (3 * copies), values.shape[1]))
        mass[locations] = values
        for i in range(n + 3 * copies):
            mass = (1 - p) * mass + p * mass[np.arange(len(mass)) ^ (1 << i)]
        return mass

    def noisy_at(point):
        return detect(diagonal(tensor([state(point)] * n))[:, None])[:, 0]

    detected = detect(raw)
    assert_allclose(detected.sum(axis=0), [1, 0, 0, 0], atol=1e-12, rtol=0)
    # Differentiate the full observed distribution, including the encoding.
    h = 1e-5
    for i, delta in enumerate(np.diag(h * scale)):
        finite = (noisy_at(center + delta) - noisy_at(center - delta)) / (2 * h)
        assert_allclose(finite, detected[:, i + 1], atol=2e-11, rtol=1e-7)
    return raw, detected


def fisher(data):
    scores = data[:, 1:] / np.sqrt(data[:, :1])
    return scores.T @ scores


def check_dense():
    n, p = 6, 0.2
    basis = dense_basis(n)
    for r in (0., 0.2):
        raw, noisy = records(basis, r, p, 0)
        _, coded = records(basis, r, p, 3)
        ideal, bare, protected = map(fisher, (raw, noisy, coded))
        assert_allclose(ideal, np.diag(spin_information(n, r)), atol=1e-12, rtol=0)
        for obtained in (bare, protected):
            assert np.linalg.eigvalsh(ideal - obtained).min() > -1e-12
        if r == 0:
            assert np.linalg.eigvalsh(bare).max() <= (1 - 2 * p)**2 + 1e-12
        assert np.linalg.eigvalsh(protected - bare).min() > 0.01
        print(f"n=6, r={r}, minimum eigenvalue (ideal / noisy / coded):",
              *(f"{np.linalg.eigvalsh(x).min():.6f}" for x in (ideal, bare, protected)))


if __name__ == "__main__":
    check_helper()
    check_dense()
    print("Noiseless, normalized (x, y, z) information")
    for n in (60, 600, 6000, 60000):
        for r in (0., n**(-3/8)):
            print(f"n={n:5d}, r={r:.6f}:", *[f"{x:.6f}" for x in spin_information(n, r)])
