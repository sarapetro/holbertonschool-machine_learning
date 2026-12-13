#!/usr/bin/env python3
"""Cluster a dataset using K-means."""

import numpy as np


def kmeans(X, k, iterations=1000):
    """Return centroids and nearest-cluster labels, or (None, None).

    Stop when centroids remain unchanged or the iteration limit is reached.
    Reinitialize empty clusters uniformly within the dataset bounds.
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2 or X.size == 0:
        return None, None
    if type(k) is not int or k <= 0:
        return None, None
    if type(iterations) is not int or iterations <= 0:
        return None, None
    try:
        low, high = X.min(axis=0), X.max(axis=0)
        C = np.random.uniform(low, high, size=(k, X.shape[1]))
        for _ in range(iterations):
            clss = np.argmin(np.sum((X[:, None] - C) ** 2, axis=2),
                             axis=1)
            updated = np.empty_like(C)
            for index in range(k):
                points = X[clss == index]
                if points.shape[0]:
                    updated[index] = points.mean(axis=0)
                else:
                    updated[index] = np.random.uniform(low, high)
            if np.array_equal(C, updated):
                return C, clss
            C = updated
        clss = np.argmin(np.sum((X[:, None] - C) ** 2, axis=2), axis=1)
        return C, clss
    except (TypeError, ValueError, OverflowError):
        return None, None
