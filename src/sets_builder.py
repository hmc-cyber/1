"""Index set construction for optimization models."""

from typing import Any

import pandas as pd


def build_index_sets(demand_df: pd.DataFrame, facility_df: pd.DataFrame) -> dict[str, Any]:
    """Build model index sets from input data."""
    return {
        "customers": demand_df.index.tolist(),
        "facilities": facility_df.index.tolist(),
    }
