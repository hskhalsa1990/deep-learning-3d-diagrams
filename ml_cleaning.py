"""Data cleaning with pandas: missing values, outliers, types, and a cleaning report."""
from __future__ import annotations

from dataclasses import dataclass, field

import pandas as pd

NUMERIC_COLS = ["age_scaled", "income_scaled", "visits", "time_on_site", "pages", "device_score"]


@dataclass
class CleaningReport:
    rows_in: int
    rows_out: int
    duplicates_removed: int = 0
    missing_before: dict = field(default_factory=dict)
    outliers_clipped: dict = field(default_factory=dict)
    notes: list = field(default_factory=list)

    def summary(self) -> str:
        lines = [f"rows: {self.rows_in} -> {self.rows_out}",
                 f"duplicates removed: {self.duplicates_removed}"]
        lines += [f"missing {k}: {v}" for k, v in self.missing_before.items() if v]
        lines += [f"outliers clipped {k}: {v}" for k, v in self.outliers_clipped.items() if v]
        lines += self.notes
        return "\n".join(lines)


def clean(df: pd.DataFrame, clip_iqr: float = 3.0) -> tuple[pd.DataFrame, CleaningReport]:
    """Clean a raw frame. Returns the cleaned frame and a report of what changed.

    Steps:
      1. Drop exact duplicate rows.
      2. Normalise text columns (strip spaces, lower-case, fill unknowns).
      3. Coerce numeric columns and record missing values.
      4. Clip outliers to the IQR fences (k * IQR beyond the quartiles).
      5. Validate the target column is binary.
    """
    rep = CleaningReport(rows_in=len(df), rows_out=0)

    before = len(df)
    out = df.drop_duplicates().copy()
    rep.duplicates_removed = before - len(out)

    if "region" in out:
        out["region"] = (out["region"].astype("string").str.strip().str.lower()
                         .fillna("unknown"))

    for col in NUMERIC_COLS:
        if col not in out:
            continue
        out[col] = pd.to_numeric(out[col], errors="coerce")
        rep.missing_before[col] = int(out[col].isna().sum())
        out[col] = out[col].fillna(out[col].median())

        q1, q3 = out[col].quantile([0.25, 0.75])
        iqr = q3 - q1
        lo, hi = q1 - clip_iqr * iqr, q3 + clip_iqr * iqr
        clipped = ((out[col] < lo) | (out[col] > hi)).sum()
        rep.outliers_clipped[col] = int(clipped)
        out[col] = out[col].clip(lo, hi)

    if "churned" in out:
        values = set(out["churned"].dropna().unique())
        if not values <= {0, 1}:
            raise ValueError(f"target 'churned' must be binary, got {sorted(values)}")
        out["churned"] = out["churned"].astype(int)

    rep.rows_out = len(out)
    return out.reset_index(drop=True), rep
