#!/usr/bin/env python3
"""Perform K-means clustering with scikit-learn."""

import sklearn.cluster


def kmeans(X, k):
    """Return the fitted cluster centroids and labels for X."""
    model = sklearn.cluster.KMeans(n_clusters=k).fit(X)
    return model.cluster_centers_, model.labels_
