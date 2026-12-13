#!/usr/bin/env python3
"""Initialize the parameters of a Gaussian mixture model."""

import numpy as np

kmeans = __import__('1-kmeans').kmeans


def initialize(X, k):
    """Return uniform priors, K-means means, and identity covariances.

    Return (None, None, None) for invalid inputs or failed clustering.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2 or X.size == 0:
        return None, None, None
    if type(k) is not int or k <= 0:
        return None, None, None
    m, _ = kmeans(X, k)
    if m is None:
        return None, None, None
    pi = np.full(k, 1 / k)
    S = np.tile(np.eye(X.shape[1]), (k, 1, 1))
    return pi, m, S
