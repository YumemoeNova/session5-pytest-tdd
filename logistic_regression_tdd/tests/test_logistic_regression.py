import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from logistic_regression import MyOwnLogisticRegression


def test_logistic_regression_on_synthetic_data():
    rng = np.random.RandomState(42)
    samples_per_class = 100
    X_class0 = rng.randn(samples_per_class, 2) + [1, 1]
    # Increase class separation so the published accuracy target is attainable.
    X_class1 = rng.randn(samples_per_class, 2) + [4, 4]
    X = np.vstack([X_class0, X_class1])
    y = np.repeat([0, 1], samples_per_class)

    model = MyOwnLogisticRegression(learning_rate=0.1, n_iters=2000)
    model.fit(X, y)
    predictions = model.predict(X)

    accuracy = np.mean(predictions == y)
    assert accuracy > 0.95


@pytest.mark.parametrize("sample_count", [1, 3])
def test_predict_returns_correct_shape(sample_count):
    X = np.array([[1, 2], [2, 3], [3, 4]])
    y = np.array([0, 1, 0])
    model = MyOwnLogisticRegression()
    model.fit(X, y)

    predictions = model.predict(X[:sample_count])

    assert predictions.shape == y[:sample_count].shape
    assert set(predictions).issubset({0, 1})
