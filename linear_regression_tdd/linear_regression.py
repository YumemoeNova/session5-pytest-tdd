import numpy as np


class MyOwnLinearRegression:
    """Fit a linear model by minimizing mean squared error."""

    def __init__(self, learning_rate=0.01, n_iters=1000):
        self.lr = learning_rate
        self.n_iters = n_iters
        self.weights = None
        self.bias = None

    def fit(self, X, y):
        n_samples, n_features = X.shape
        self.weights = np.zeros(n_features)
        self.bias = 0.0

        for _ in range(self.n_iters):
            errors = self.predict(X) - y
            weight_gradient = (2.0 / n_samples) * (X.T @ errors)
            bias_gradient = 2.0 * errors.mean()

            self.weights -= self.lr * weight_gradient
            self.bias -= self.lr * bias_gradient

    def predict(self, X):
        return X @ self.weights + self.bias
