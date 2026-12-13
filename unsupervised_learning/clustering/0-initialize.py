#!/usr/bin/env python3
"""Initialize centroids for K-means clustering."""

import numpy as np


def initialize(X, k):
    """Return k uniformly sampled centroids within the dataset bounds.

    Return None if X is not a nonempty two-dimensional array or k is
    not a positive integer.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2 or X.size == 0:
        return None
    if type(k) is not int or k <= 0:
        return None
    try:
        return np.random.uniform(X.min(axis=0), X.max(axis=0),
                                 size=(k, X.shape[1]))
    except (TypeError, ValueError, OverflowError):
        return None
