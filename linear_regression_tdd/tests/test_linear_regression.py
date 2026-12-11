import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from linear_regression import MyOwnLinearRegression


def test_linear_regression_on_random_data():
    rng = np.random.RandomState(42)
    X = rng.rand(100, 1) * 10
    y = 3.0 * X[:, 0] + 2.0 + rng.randn(100) * 0.5

    model = MyOwnLinearRegression(learning_rate=0.01, n_iters=2000)
    model.fit(X, y)

    assert abs(model.weights[0] - 3.0) < 0.3
    assert abs(model.bias - 2.0) < 0.3


@pytest.mark.parametrize("sample_count", [1, 3])
def test_predict_returns_correct_shape(sample_count):
    X = np.array([[1], [2], [3]])
    y = np.array([2, 4, 6])
    model = MyOwnLinearRegression()
    model.fit(X, y)

    predictions = model.predict(X[:sample_count])

    assert predictions.shape == y[:sample_count].shape
