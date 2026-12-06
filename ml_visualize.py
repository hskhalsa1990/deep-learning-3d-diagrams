"""Data visualisation: distributions, correlations, class balance, missingness, 3D view."""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from ml_cleaning import NUMERIC_COLS  # noqa: E402


def plot_missingness(raw: pd.DataFrame, path: Path) -> Path:
    miss = raw.isna().mean().sort_values(ascending=False) * 100
    fig, ax = plt.subplots(figsize=(7, 4))
    miss.plot.barh(ax=ax, color="#2b6cb0")
    ax.set_xlabel("% missing")
    ax.set_title("Missing values per column (raw data)")
    fig.tight_layout(); fig.savefig(path, dpi=130); plt.close(fig)
    return path


def plot_distributions(df: pd.DataFrame, path: Path) -> Path:
    fig, axes = plt.subplots(2, 3, figsize=(11, 6))
    for ax, col in zip(axes.ravel(), NUMERIC_COLS):
        ax.hist(df[col].dropna(), bins=30, color="#6fa8e6", edgecolor="white")
        ax.set_title(col)
    fig.suptitle("Feature distributions (after cleaning)")
    fig.tight_layout(); fig.savefig(path, dpi=130); plt.close(fig)
    return path


def plot_correlation(df: pd.DataFrame, path: Path) -> Path:
    corr = df[NUMERIC_COLS].corr()
    fig, ax = plt.subplots(figsize=(7, 6))
    im = ax.imshow(corr, cmap="RdBu_r", vmin=-1, vmax=1)
    ax.set_xticks(range(len(NUMERIC_COLS)), NUMERIC_COLS, rotation=45, ha="right")
    ax.set_yticks(range(len(NUMERIC_COLS)), NUMERIC_COLS)
    for i in range(len(corr)):
        for j in range(len(corr)):
            ax.text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center", fontsize=8)
    fig.colorbar(im, ax=ax, shrink=0.8)
    ax.set_title("Feature correlations")
    fig.tight_layout(); fig.savefig(path, dpi=130); plt.close(fig)
    return path


def plot_class_balance(df: pd.DataFrame, path: Path) -> Path:
    counts = df["churned"].value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(5, 4))
    ax.bar(["stayed (0)", "churned (1)"], counts.values, color=["#9aa5b1", "#2b6cb0"])
    for i, v in enumerate(counts.values):
        ax.text(i, v, str(v), ha="center", va="bottom")
    ax.set_title("Class balance")
    fig.tight_layout(); fig.savefig(path, dpi=130); plt.close(fig)
    return path


def plot_3d_features(df: pd.DataFrame, path: Path) -> Path:
    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection="3d")
    colors = np.where(df["churned"] == 1, "#2b6cb0", "#c0504d")
    sample = df.sample(min(400, len(df)), random_state=0)
    c = np.where(sample["churned"] == 1, "#2b6cb0", "#c0504d")
    ax.scatter(sample["age_scaled"], sample["income_scaled"], sample["time_on_site"],
               c=c, s=18, alpha=0.7)
    ax.set_xlabel("age_scaled"); ax.set_ylabel("income_scaled"); ax.set_zlabel("time_on_site")
    ax.set_title("3D view of three features (blue = churned)")
    fig.tight_layout(); fig.savefig(path, dpi=130); plt.close(fig)
    return path


def make_all(raw: pd.DataFrame, clean_df: pd.DataFrame, out_dir: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    return [
        plot_missingness(raw, out_dir / "ml_fig_missingness.png"),
        plot_distributions(clean_df, out_dir / "ml_fig_distributions.png"),
        plot_correlation(clean_df, out_dir / "ml_fig_correlation.png"),
        plot_class_balance(clean_df, out_dir / "ml_fig_class_balance.png"),
        plot_3d_features(clean_df, out_dir / "ml_fig_features_3d.png"),
    ]
