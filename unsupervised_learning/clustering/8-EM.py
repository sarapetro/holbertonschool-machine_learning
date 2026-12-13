#!/usr/bin/env python3
"""Fit a Gaussian mixture model with expectation maximization."""

import numpy as np

initialize = __import__('4-initialize').initialize
expectation = __import__('6-expectation').expectation
maximization = __import__('7-maximization').maximization


def expectation_maximization(X, k, iterations=1000, tol=1e-5, verbose=False):
    """Return fitted priors, means, covariances, posteriors and likelihood.

    Stop after at most iterations updates or when the absolute likelihood
    change is at most tol. Return five None values on failure.
    """
    failure = (None, None, None, None, None)
    if not isinstance(X, np.ndarray) or X.ndim != 2 or X.size == 0:
        return failure
    if type(k) is not int or k <= 0:
        return failure
    if type(iterations) is not int or iterations <= 0:
        return failure
    if type(tol) is not float or not np.isfinite(tol) or tol < 0:
        return failure
    if type(verbose) is not bool:
        return failure
    pi, m, S = initialize(X, k)
    if pi is None or m is None or S is None:
        return failure
    previous = None
    for i in range(iterations + 1):
        g, likelihood = expectation(X, pi, m, S)
        if g is None or likelihood is None:
            return failure
        converged = (previous is not None
                     and abs(likelihood - previous) <= tol)
        finished = converged or i == iterations
        if verbose and (i % 10 == 0 or finished):
            print("Log Likelihood after {} iterations: {}".format(
                i, round(likelihood, 5)))
        if finished:
            return pi, m, S, g, likelihood
        previous = likelihood
        pi, m, S = maximization(X, g)
        if pi is None or m is None or S is None:
            return failure
