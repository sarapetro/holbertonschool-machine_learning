#!/usr/bin/env python3
"""Evaluate the probability density of a multivariate Gaussian."""

import numpy as np


def pdf(X, m, S):
    """Return Gaussian densities clipped to 1e-300, or None on failure."""
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None
    d = X.shape[1]
    if d == 0 or not isinstance(m, np.ndarray) or m.shape != (d,):
        return None
    if not isinstance(S, np.ndarray) or S.shape != (d, d):
        return None
    try:
        if not (np.isfinite(X).all() and np.isfinite(m).all()
                and np.isfinite(S).all() and np.allclose(S, S.T)):
            return None
        np.linalg.cholesky(S)
        centered = X - m
        exponent = np.sum((centered @ np.linalg.inv(S)) * centered,
                          axis=1)
        normalizer = np.sqrt((2 * np.pi) ** d * np.linalg.det(S))
        return np.maximum(np.exp(-0.5 * exponent) / normalizer, 1e-300)
    except (TypeError, ValueError, np.linalg.LinAlgError):
        return None
