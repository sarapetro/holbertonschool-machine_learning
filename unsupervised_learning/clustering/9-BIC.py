#!/usr/bin/env python3
"""Select a Gaussian mixture model using Bayesian information criterion."""

import numpy as np

expectation_maximization = __import__('8-EM').expectation_maximization


def BIC(X, kmin=1, kmax=None, iterations=1000, tol=1e-5, verbose=False):
    """Return the best cluster count, parameters, likelihoods and BICs.

    Evaluate the inclusive cluster range, defaulting kmax to the number
    of data points. Return four None values on invalid input or fit failure.
    """
    failure = (None, None, None, None)
    if not isinstance(X, np.ndarray) or X.ndim != 2 or X.size == 0:
        return failure
    n, d = X.shape
    if type(kmin) is not int or kmin <= 0:
        return failure
    if kmax is None:
        kmax = n
    if type(kmax) is not int or kmax <= kmin or kmax > n:
        return failure
    if type(iterations) is not int or iterations <= 0:
        return failure
    if type(tol) is not float or not np.isfinite(tol) or tol < 0:
        return failure
    if type(verbose) is not bool:
        return failure

    likelihoods = np.empty(kmax - kmin + 1)
    scores = np.empty_like(likelihoods)
    best_k, best_result, best_score = None, None, np.inf
    log_n = np.log(n)
    for k in range(kmin, kmax + 1):
        pi, m, S, g, likelihood = expectation_maximization(
            X, k, iterations, tol, verbose)
        if pi is None or m is None or S is None or g is None:
            return failure
        if likelihood is None or not np.isfinite(likelihood):
            return failure
        parameters = k - 1 + k * d + k * d * (d + 1) / 2
        score = parameters * log_n - 2 * likelihood
        likelihoods[k - kmin] = likelihood
        scores[k - kmin] = score
        if score < best_score:
            best_k, best_result, best_score = k, (pi, m, S), score
    return best_k, best_result, likelihoods, scores
