import numpy as np

from ml_cleaning import clean
from ml_data import make_demo_frame
from ml_models import NumpyMLP, sklearn_models
from ml_run import main


def test_clean_removes_duplicates_and_normalises_region():
    df = make_demo_frame(200)
    df.loc[0, "region"] = "  NORTH "
    df.loc[len(df)] = df.iloc[0]
    out, rep = clean(df)
    assert len(out) <= len(df)
    assert out["region"].str.islower().all()
    assert rep.duplicates_removed >= 1


def test_clean_fills_missing_and_clips_outliers():
    df = make_demo_frame(300)
    df.loc[0, "visits"] = 1e9
    out, rep = clean(df)
    assert out["visits"].isna().sum() == 0
    assert out["visits"].max() < 1e9
    assert rep.outliers_clipped["visits"] >= 1


def test_mlp_learns_separable_data():
    rng = np.random.default_rng(0)
    X = rng.normal(size=(400, 2))
    y = (X[:, 0] + X[:, 1] > 0).astype(int)
    model = NumpyMLP(n_in=2, lr=0.1).fit(X, y, epochs=60)
    assert (model.predict(X) == y).mean() > 0.9


def test_sklearn_models_fit_on_demo():
    df, _ = clean(make_demo_frame(300))
    X, y = df.drop(columns="churned"), df["churned"]
    for name, model in sklearn_models().items():
        model.fit(X, y)
        assert len(model.predict(X)) == len(y), name


def test_end_to_end_results_table():
    results = main()
    assert set(results["model"]) == {"logistic_regression", "random_forest", "numpy_deep_net"}
    assert (results["accuracy"] > 0.6).all()


def test_make_demo_frame_has_missing_values():
    from ml_data import make_demo_frame

    df = make_demo_frame(500)
    assert df["visits"].isna().sum() > 0
    assert set(df["region"].unique()) <= {"north", "south", "east", "west"}


def test_clean_rejects_non_binary_target():
    import pandas as pd
    import pytest

    from ml_cleaning import clean

    df = pd.DataFrame({"age_scaled": [1.0, 2.0], "churned": [0, 2]})
    with pytest.raises(ValueError):
        clean(df)


def test_clean_coerces_bad_numbers_to_missing():
    import pandas as pd

    from ml_cleaning import clean

    df = pd.DataFrame({"visits": ["1", "x", "3"], "churned": [0, 1, 0]})
    out, rep = clean(df)
    assert out["visits"].isna().sum() == 0
    assert rep.missing_before["visits"] == 1
