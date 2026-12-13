# Clustering

Unsupervised learning algorithms for grouping similar data points.

## 0. Initialize K-means

`0-initialize.py` defines `initialize(X, k)`, which samples `k` centroids
uniformly between the minimum and maximum of each dataset dimension.
It uses one NumPy uniform sampling call and no loops, returning `None`
for invalid inputs.

## 1. K-means

`1-kmeans.py` defines `kmeans(X, k, iterations=1000)`, returning cluster
centroids and the nearest-centroid label for every data point. It stops
when centroids stabilize or the iteration limit is reached and resamples
empty clusters within the dataset bounds. Invalid inputs return
`(None, None)`.

## 2. Variance

`2-variance.py` defines `variance(X, C)`, which sums the squared distance
from each data point to its nearest centroid without loops. Invalid
inputs return `None`.

## 3. Optimize k

`3-optimum.py` defines `optimum_k(X, kmin=1, kmax=None, iterations=1000)`.
It tests an inclusive range of at least two cluster counts, defaulting
`kmax` to the number of data points. It returns each K-means result and
the reduction in variance relative to `kmin`, or `(None, None)` on failure.

## 4. Initialize GMM

`4-initialize.py` defines `initialize(X, k)` for a Gaussian mixture model.
It returns equal cluster priors, means initialized by K-means, and an
identity covariance matrix for each cluster, without loops. Invalid inputs
or failed clustering return `(None, None, None)`.

## 5. Gaussian PDF

`5-pdf.py` defines `pdf(X, m, S)` to evaluate a multivariate Gaussian
density for each data point, with a minimum density of `1e-300`.
It uses no loops or diagonal extraction. Invalid inputs or covariance
matrices that are not positive definite return `None`.

## 6. Expectation

`6-expectation.py` defines `expectation(X, pi, m, S)` for the GMM
expectation step. It uses Gaussian PDFs to return normalized posterior
probabilities and total log likelihood, with one loop over clusters.
Invalid parameters or failed density evaluations return `(None, None)`.

## 7. Maximization

`7-maximization.py` defines `maximization(X, g)` for the GMM maximization
step. It returns updated priors, weighted means, and weighted covariance
matrices using one loop over clusters. Weights must sum to one for each
data point. Invalid inputs or clusters with zero total weight return
`(None, None, None)`.

## 8. Expectation Maximization

`8-EM.py` defines
`expectation_maximization(X, k, iterations=1000, tol=1e-5, verbose=False)`.
It fits a GMM until the likelihood change is within tolerance or the update
limit is reached. It returns the fitted parameters, posteriors and log
likelihood. Verbose mode reports iteration zero, every ten updates, and
the final iteration. Failures return five `None` values.

## 9. Bayesian Information Criterion

`9-BIC.py` defines
`BIC(X, kmin=1, kmax=None, iterations=1000, tol=1e-5, verbose=False)`.
It fits each cluster count in the inclusive range and selects the smallest
BIC using full covariance parameter counts. It returns the best count and
parameters plus arrays of likelihoods and BIC scores. Invalid inputs or
failed fits return four `None` values.

## 10. K-means with scikit-learn

`10-kmeans.py` defines `kmeans(X, k)` using `sklearn.cluster.KMeans`.
It returns the fitted centroids and each data point's cluster label.

## 11. GMM with scikit-learn

`11-gmm.py` defines `gmm(X, k)` using `sklearn.mixture.GaussianMixture`.
It returns cluster priors, means, full covariance matrices, predicted
cluster labels, and the scalar BIC for the fitted model with `k` clusters.

## 12. Agglomerative clustering

`12-agglomerative.py` defines `agglomerative(X, dist)` using Ward linkage.
It displays a dendrogram colored at the distance threshold and returns
cluster labels based on the maximum cophenetic distance `dist`.
