"""Compare ordered-pair order statistics on exact probability masses with CDF iteration."""
from collections import defaultdict
from fractions import Fraction as Q


def half_level(masses, chooser):
    shifted = defaultdict(Q)
    for x, weight in masses.items():
        shifted[x - 1] += weight / 2
        shifted[x + 1] += weight / 2
    result = defaultdict(Q)
    for x, wx in shifted.items():
        for y, wy in shifted.items():
            result[chooser(x, y)] += wx * wy
    assert sum(result.values()) == 1
    return result


def cdf_round(x):
    def y(i):
        return 1 - (1 - (x(i - 1) + x(i)) / 2) ** 2

    return lambda i: ((y(i) + y(i + 1)) / 2) ** 2


masses = {0: Q(1)}
profile = lambda i: Q(i >= 0)
for n in range(1, 6):
    masses = half_level(half_level(masses, min), max)
    previous = profile
    cache = {i: cdf_round(previous)(i) for i in range(-7, 8)}
    profile = lambda i, cache=cache: cache.get(i, Q(i >= 0))
    for i in range(-n - 1, n + 2):
        assert profile(i) == sum(v for x, v in masses.items() if x <= 2 * i)
    if n == 1:
        assert masses == {-2: Q(9, 64), 0: Q(40, 64), 2: Q(15, 64)}
print("PASS exact mass-function/CDF comparison for five rounds and the explicit one-round law.")
