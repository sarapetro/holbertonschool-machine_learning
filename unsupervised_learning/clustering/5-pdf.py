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
        factor = np.linalg.cholesky(S)
        centered = np.linalg.solve(factor, (X - m).T)
        log_det = np.linalg.slogdet(S)[1]
        log_P = -0.5 * (d * np.log(2 * np.pi) + log_det
                        + np.sum(centered ** 2, axis=0))
        return np.maximum(np.exp(log_P), 1e-300)
    except (TypeError, ValueError, np.linalg.LinAlgError):
        return None
