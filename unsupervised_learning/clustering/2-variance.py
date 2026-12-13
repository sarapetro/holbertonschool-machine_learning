#!/usr/bin/env python3
"""Calculate the total intra-cluster variance of a dataset."""

import numpy as np


def variance(X, C):
    """Sum squared distances to the nearest centroid, or return None.

    X and C must be nonempty two-dimensional arrays with matching
    feature dimensions.
    """
    if not isinstance(X, np.ndarray) or not isinstance(C, np.ndarray):
        return None
    if X.ndim != 2 or C.ndim != 2 or X.size == 0 or C.size == 0:
        return None
    if X.shape[1] != C.shape[1]:
        return None
    try:
        distances = np.sum((X[:, None] - C) ** 2, axis=2)
        return np.min(distances, axis=1).sum()
    except (TypeError, ValueError, OverflowError):
        return None
