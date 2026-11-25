"""Gambler's ruin: start with k, win 1 with probability p or lose 1, stop at 0 or N.

win_probability(k, N, p)     chance of reaching N before 0
expected_duration(k, N, p)   expected number of bets until either happens
exact_table(N, p)            both quantities for every k, by solving the recurrences with fractions
simulate(k, N, p, runs, rng) Monte Carlo estimate of both
"""
from fractions import Fraction
import random


def win_probability(k, N, p):
    if not 0 <= k <= N:
        raise ValueError("need 0 <= k <= N")
    q = 1 - p
    if p == q:
        return k / N
    r = q / p
    return (1 - r ** k) / (1 - r ** N)


def expected_duration(k, N, p):
    if not 0 <= k <= N:
        raise ValueError("need 0 <= k <= N")
    q = 1 - p
    if p == q:
        return k * (N - k)
    return k / (q - p) - N / (q - p) * win_probability(k, N, p)


def exact_table(N, p):
    """Solve P_k = p P_{k+1} + q P_{k-1} and D_k = 1 + p D_{k+1} + q D_{k-1} exactly.

    Uses the shooting method: both recurrences are linear, so write P_k and D_k as a + b x
    in the unknown x = P_1 (or D_1) and pick x to hit the boundary at N.
    """
    p = Fraction(p)
    q = 1 - p

    def run(const):
        a, b = [Fraction(0), Fraction(0)], [Fraction(0), Fraction(1)]
        for k in range(1, N):
            a.append((a[k] - q * a[k - 1] - const) / p)
            b.append((b[k] - q * b[k - 1]) / p)
        return a, b

    a, b = run(0)
    x = (1 - a[N]) / b[N]
    win = [a[k] + b[k] * x for k in range(N + 1)]
    a, b = run(1)
    x = -a[N] / b[N]
    dur = [a[k] + b[k] * x for k in range(N + 1)]
    return win, dur


def simulate(k, N, p, runs=10000, rng=None):
    rng = rng or random.Random()
    wins = steps = 0
    for _ in range(runs):
        x = k
        while 0 < x < N:
            x += 1 if rng.random() < p else -1
            steps += 1
        wins += x == N
    return wins / runs, steps / runs
