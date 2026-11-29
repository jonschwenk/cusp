"""Aggregation-specific QA helpers for release-facing artifacts."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import pandas as pd

from cusp.aggregate import AGGREGATED_COLUMNS
from cusp.data_utils import read_csv_with_grid_ids


@dataclass
class AggregateCheckResult:
    mask: pd.Series
    details: pd.DataFrame
    stats: dict[str, Any] | None = None

    def count(self) -> int:
        return int(self.mask.sum())


def load_aggregated_csv(path: str) -> pd.DataFrame:
    """Load an aggregation CSV with a stable QA row index."""

    df = read_csv_with_grid_ids(path)
    df.insert(0, "row_index", df.index)
    return df


def check_cusp_30m_id(df: pd.DataFrame, *, id_column: str = "cusp_30m_id") -> AggregateCheckResult:
    """Ensure aggregated IDs are present and unique."""

    missing = df[id_column].isna() | (df[id_column].astype("string").str.strip() == "")
    duplicate = df[id_column].duplicated(keep=False) & ~missing
    mask = missing | duplicate
    details = df.loc[mask, ["row_index", id_column, "year", "date", "lat", "lon"]].copy()
    details[f"flag_missing_{id_column}"] = missing.loc[details.index]
    details[f"flag_duplicate_{id_column}"] = duplicate.loc[details.index]
    return AggregateCheckResult(
        mask=mask,
        details=details,
        stats={
            f"n_missing_{id_column}": int(missing.sum()),
            f"n_duplicate_{id_column}": int(duplicate.sum()),
        },
    )


def check_pf_observed_fraction(df: pd.DataFrame, *, id_column: str = "cusp_30m_id") -> AggregateCheckResult:
    """Ensure aggregated pf_observed stays within [0, 1]."""

    values = pd.to_numeric(df["pf_observed"], errors="coerce")
    mask = values.isna() | (values < 0) | (values > 1)
    details = df.loc[mask, ["row_index", id_column, "pf_observed", "year", "date"]].copy()
    return AggregateCheckResult(
        mask=mask,
        details=details,
        stats={"n_invalid_pf_observed_fraction": int(mask.sum())},
    )


def check_n_grouped(df: pd.DataFrame, *, id_column: str = "cusp_30m_id") -> AggregateCheckResult:
    """Ensure aggregated groups contain at least one member."""

    values = pd.to_numeric(df["n_grouped"], errors="coerce")
    mask = values.isna() | (values < 1) | values.mod(1).ne(0)
    details = df.loc[mask, ["row_index", id_column, "n_grouped", "year", "date"]].copy()
    return AggregateCheckResult(
        mask=mask,
        details=details,
        stats={"n_invalid_n_grouped": int(mask.sum())},
    )


def check_membership_integrity(
    aggregated: pd.DataFrame, membership: pd.DataFrame, *, id_column: str = "cusp_30m_id",
) -> AggregateCheckResult:
    """Ensure membership rows reference valid aggregation IDs and are unique."""

    aggregated_ids = set(aggregated[id_column].astype("string"))
    missing_parent = ~membership[id_column].astype("string").isin(aggregated_ids)
    duplicate_pairs = membership.duplicated(subset=[id_column, "cusp_obs_id"], keep=False)
    duplicate_observations = membership["cusp_obs_id"].duplicated(keep=False)
    missing_observations = membership["cusp_obs_id"].isna() | membership["cusp_obs_id"].astype("string").str.strip().eq("")
    mask = missing_parent | duplicate_pairs | duplicate_observations | missing_observations
    details = membership.loc[mask, [id_column, "cusp_obs_id"]].copy()
    details["flag_missing_parent"] = missing_parent.loc[details.index]
    details["flag_duplicate_pair"] = duplicate_pairs.loc[details.index]
    details["flag_duplicate_observation"] = duplicate_observations.loc[details.index]
    details["flag_missing_observation"] = missing_observations.loc[details.index]
    return AggregateCheckResult(
        mask=mask,
        details=details,
        stats={
            "n_missing_parent": int(missing_parent.sum()),
            "n_duplicate_pairs": int(duplicate_pairs.sum()),
            "n_duplicate_observations": int(duplicate_observations.sum()),
            "n_missing_observations": int(missing_observations.sum()),
        },
    )


def check_group_member_counts(
    aggregated: pd.DataFrame, membership: pd.DataFrame, *, id_column: str = "cusp_30m_id",
) -> AggregateCheckResult:
    """Require every aggregate to have exactly n_grouped membership rows."""

    actual = aggregated[id_column].map(membership.groupby(id_column).size()).fillna(0)
    expected = pd.to_numeric(aggregated["n_grouped"], errors="coerce")
    mask = actual.ne(expected)
    details = aggregated.loc[mask, ["row_index", id_column, "n_grouped"]].copy()
    details["membership_count"] = actual.loc[details.index]
    return AggregateCheckResult(mask=mask, details=details)
