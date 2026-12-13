#!/usr/bin/env python3
"""Compute the expectation step for a Gaussian mixture model."""

import numpy as np

pdf = __import__('5-pdf').pdf


def expectation(X, pi, m, S):
    """Return posterior probabilities and total log likelihood.

    Return (None, None) for invalid parameters or failed PDF evaluation.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2 or X.size == 0:
        return None, None
    if not isinstance(pi, np.ndarray) or pi.ndim != 1 or pi.size == 0:
        return None, None
    k, d = pi.size, X.shape[1]
    if not isinstance(m, np.ndarray) or m.shape != (k, d):
        return None, None
    if not isinstance(S, np.ndarray) or S.shape != (k, d, d):
        return None, None
    try:
        if not (np.isfinite(pi).all() and np.all(pi >= 0)
                and np.all(pi <= 1) and np.isclose(pi.sum(), 1)):
            return None, None
        weighted = np.empty((k, X.shape[0]))
        for index in range(k):
            density = pdf(X, m[index], S[index])
            if density is None:
                return None, None
            weighted[index] = pi[index] * density
        totals = weighted.sum(axis=0)
        if not np.isfinite(totals).all() or np.any(totals <= 0):
            return None, None
        return weighted / totals, np.log(totals).sum()
    except (TypeError, ValueError, OverflowError):
        return None, None
