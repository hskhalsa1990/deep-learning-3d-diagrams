"""End-to-end run: python ml_run.py"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import train_test_split

from ml_cleaning import clean
from ml_data import make_demo_frame
from ml_visualize import make_all
from ml_models import NUMERIC, NumpyMLP, preprocessor, sklearn_models

REPORTS = Path(__file__).resolve().parent


def main() -> pd.DataFrame:
    raw = make_demo_frame()
    df, report = clean(raw)
    print(report.summary(), "\n")
    figs = make_all(raw, df, REPORTS)
    print("figures:", ", ".join(f.name for f in figs), "\n")

    X = df[NUMERIC + ["region"]]
    y = df["churned"].to_numpy()
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, stratify=y, random_state=0)

    rows = []
    for name, model in sklearn_models().items():
        model.fit(X_tr, y_tr)
        pred = model.predict(X_te)
        rows.append({"model": name, "accuracy": accuracy_score(y_te, pred),
                     "f1": f1_score(y_te, pred)})

    # Deep network: preprocess with the same fitted transformer
    prep = preprocessor().fit(X_tr)
    Xtr_t = prep.transform(X_tr).astype(float)
    Xte_t = prep.transform(X_te).astype(float)
    mlp = NumpyMLP(n_in=Xtr_t.shape[1]).fit(Xtr_t, y_tr, epochs=150)
    pred = mlp.predict(Xte_t)
    rows.append({"model": "numpy_deep_net", "accuracy": accuracy_score(y_te, pred),
                 "f1": f1_score(y_te, pred)})

    results = pd.DataFrame(rows).sort_values("accuracy", ascending=False).reset_index(drop=True)
    REPORTS.mkdir(parents=True, exist_ok=True)
    results.to_csv(REPORTS / "ml_results.csv", index=False)
    print(results.round(4).to_string(index=False))
    return results


if __name__ == "__main__":
    sys.exit(0 if not main().empty else 1)
