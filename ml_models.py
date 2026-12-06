"""scikit-learn baselines and a small NumPy deep neural network."""
from __future__ import annotations

import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

NUMERIC = ["age_scaled", "income_scaled", "visits", "time_on_site", "pages", "device_score"]
CATEGORICAL = ["region"]


def preprocessor() -> ColumnTransformer:
    numeric = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
    categorical = OneHotEncoder(handle_unknown="ignore")
    return ColumnTransformer([("num", numeric, NUMERIC), ("cat", categorical, CATEGORICAL)])


def sklearn_models() -> dict:
    return {
        "logistic_regression": make_pipeline(preprocessor(), LogisticRegression(max_iter=1000)),
        "random_forest": make_pipeline(preprocessor(),
                                       RandomForestClassifier(n_estimators=200, random_state=0)),
    }


class NumpyMLP:
    """Two hidden-layer network trained with mini-batch gradient descent."""

    def __init__(self, n_in: int, hidden: int = 16, lr: float = 0.05, seed: int = 0):
        rng = np.random.default_rng(seed)
        self.W1 = rng.normal(0, np.sqrt(2 / n_in), (n_in, hidden))
        self.b1 = np.zeros(hidden)
        self.W2 = rng.normal(0, np.sqrt(2 / hidden), (hidden, hidden))
        self.b2 = np.zeros(hidden)
        self.W3 = rng.normal(0, np.sqrt(1 / hidden), (hidden, 1))
        self.b3 = np.zeros(1)
        self.lr = lr

    @staticmethod
    def _sigmoid(z):
        return 1 / (1 + np.exp(-np.clip(z, -30, 30)))

    def forward(self, X):
        self.a1 = np.maximum(0, X @ self.W1 + self.b1)
        self.a2 = np.maximum(0, self.a1 @ self.W2 + self.b2)
        self.p = self._sigmoid(self.a2 @ self.W3 + self.b3).ravel()
        return self.p

    def fit(self, X, y, epochs: int = 200, batch: int = 64, seed: int = 0):
        rng = np.random.default_rng(seed)
        n = len(X)
        for _ in range(epochs):
            idx = rng.permutation(n)
            for s in range(0, n, batch):
                b = idx[s:s + batch]
                xb, yb = X[b], y[b].reshape(-1, 1)
                self.forward(xb)
                m = len(b)
                dz3 = (self.p.reshape(-1, 1) - yb) / m          # sigmoid + BCE gradient
                dW3 = self.a2.T @ dz3; db3 = dz3.sum(0)
                da2 = dz3 @ self.W3.T * (self.a2 > 0)
                dW2 = self.a1.T @ da2; db2 = da2.sum(0)
                da1 = da2 @ self.W2.T * (self.a1 > 0)
                dW1 = xb.T @ da1; db1 = da1.sum(0)
                for name, g in [("W3", dW3), ("b3", db3), ("W2", dW2),
                                ("b2", db2), ("W1", dW1), ("b1", db1)]:
                    setattr(self, name, getattr(self, name) - self.lr * g)
        return self

    def predict(self, X, threshold: float = 0.5):
        return (self.forward(X) >= threshold).astype(int)
