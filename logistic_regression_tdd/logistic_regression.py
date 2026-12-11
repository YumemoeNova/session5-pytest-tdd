import numpy as np


class MyOwnLogisticRegression:
    """Fit a binary classifier by minimizing binary cross-entropy."""

    def __init__(self, learning_rate=0.001, n_iters=1000):
        self.lr = learning_rate
        self.n_iters = n_iters
        self.weights = None
        self.bias = None

    def fit(self, X, y):
        n_samples, n_features = X.shape
        self.weights = np.zeros(n_features)
        self.bias = 0.0

        for _ in range(self.n_iters):
            scores = X @ self.weights + self.bias
            errors = self._sigmoid(scores) - y
            weight_gradient = (X.T @ errors) / n_samples
            bias_gradient = errors.mean()

            self.weights -= self.lr * weight_gradient
            self.bias -= self.lr * bias_gradient

    def predict(self, X):
        scores = X @ self.weights + self.bias
        return (self._sigmoid(scores) > 0.5).astype(int)

    def _sigmoid(self, scores):
        # Compute 1 / (1 + exp(-scores)) without overflow for large negative scores.
        return np.exp(-np.logaddexp(0.0, -scores))
