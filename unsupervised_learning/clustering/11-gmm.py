#!/usr/bin/env python3
"""Fit a Gaussian mixture model using scikit-learn."""

import sklearn.mixture


def gmm(X, k):
    """Return fitted priors, means, covariances, labels and model BIC."""
    model = sklearn.mixture.GaussianMixture(n_components=k).fit(X)
    clss = model.predict(X)
    return (model.weights_, model.means_, model.covariances_,
            clss, model.bic(X))
