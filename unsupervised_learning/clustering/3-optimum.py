#!/usr/bin/env python3
"""Compare cluster counts using reductions in intra-cluster variance."""

import numpy as np

kmeans = __import__('1-kmeans').kmeans
variance = __import__('2-variance').variance


def optimum_k(X, kmin=1, kmax=None, iterations=1000):
    """Return K-means results and variance reductions for each cluster count.

    Test every count from kmin through kmax, defaulting kmax to the number
    of data points. Return (None, None) for invalid inputs or failed fits.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2 or X.size == 0:
        return None, None
    if type(kmin) is not int or kmin <= 0:
        return None, None
    if kmax is None:
        kmax = X.shape[0]
    if type(kmax) is not int or kmax <= kmin or kmax > X.shape[0]:
        return None, None
    if type(iterations) is not int or iterations <= 0:
        return None, None

    results, d_vars = [], []
    baseline = None
    for k in range(kmin, kmax + 1):
        C, clss = kmeans(X, k, iterations)
        if C is None or clss is None:
            return None, None
        var = variance(X, C)
        if var is None:
            return None, None
        if baseline is None:
            baseline = var
        results.append((C, clss))
        d_vars.append(baseline - var)
    return results, d_vars
