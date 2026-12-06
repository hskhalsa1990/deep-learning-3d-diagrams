"""Build a demo dataset with pandas and inject realistic messiness."""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.datasets import make_classification


def make_demo_frame(n_samples: int = 1000, seed: int = 42) -> pd.DataFrame:
    X, y = make_classification(
        n_samples=n_samples, n_features=6, n_informative=4,
        n_redundant=0, class_sep=1.2, random_state=seed,
    )
    rng = np.random.default_rng(seed)
    df = pd.DataFrame(X, columns=["age_scaled", "income_scaled", "visits",
                                  "time_on_site", "pages", "device_score"])
    df["region"] = rng.choice(["north", "south", "east", "west"], size=n_samples)
    df["churned"] = y

    # Introduce missing values, as real data has
    for col in ["income_scaled", "visits"]:
        mask = rng.random(n_samples) < 0.08
        df.loc[mask, col] = np.nan
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Basic cleaning: drop duplicates, fix types, strip text columns."""
    out = df.drop_duplicates().copy()
    out["region"] = out["region"].astype("string").str.strip().str.lower()
    return out.reset_index(drop=True)
