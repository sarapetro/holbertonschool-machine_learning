#!/usr/bin/env python3
"""Compute the maximization step for a Gaussian mixture model."""

import numpy as np


def maximization(X, g):
    """Return updated priors, means, and weighted covariance matrices.

    Return (None, None, None) for invalid inputs or zero-mass clusters.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2 or X.size == 0:
        return None, None, None
    if not isinstance(g, np.ndarray) or g.ndim != 2 or g.shape[0] == 0:
        return None, None, None
    n, d = X.shape
    if g.shape[1] != n:
        return None, None, None
    try:
        if not (np.isfinite(X).all() and np.isfinite(g).all()
                and np.all(g >= 0) and np.all(g <= 1)
                and np.allclose(g.sum(axis=0), 1)):
            return None, None, None
        mass = g.sum(axis=1)
        if np.any(mass <= 0):
            return None, None, None
        pi = mass / n
        m = (g @ X) / mass[:, None]
        S = np.empty((g.shape[0], d, d))
        for index in range(g.shape[0]):
            centered = X - m[index]
            S[index] = ((centered.T * g[index]) @ centered) / mass[index]
        return pi, m, S
    except (TypeError, ValueError, OverflowError):
        return None, None, None
