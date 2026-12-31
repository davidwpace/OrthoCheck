"""Contract: population variance of nonempty, modest finite samples."""
from fractions import Fraction
from math import isclose, isfinite

CASES = [(4,), (3, 3), (1, 3), (-3, 0, 6), (100000001, 100000003)]
TOL = 1e-12


def reference(xs):
    # Pairwise identity avoids forming or subtracting a sample mean.
    return sum((Fraction(x) - y)**2 for x in xs for y in xs) / (2 * len(xs)**2)


def audit(candidate):
    failures = []
    for xs in CASES:
        try:
            v = candidate(xs)
            comparisons = {
                "pairwise": (v, float(reference(xs))),
                "translation": (candidate(tuple(x + 7 for x in xs)), v),
                "scale": (candidate(tuple(3*x for x in xs)), 9*v),
                "replication": (candidate(xs + xs), v),
            }
            if not isfinite(v) or v < 0:
                failures.append([xs, "finite and nonnegative"])
            for rule, (actual, expected) in comparisons.items():
                if not isfinite(actual) or not isclose(actual, expected, rel_tol=TOL, abs_tol=TOL):
                    failures.append([xs, rule, repr(actual), repr(expected)])
        except Exception as exc:
            failures.append([xs, "exception", type(exc).__name__])
    return failures
