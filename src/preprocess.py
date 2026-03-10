"""Data preprocessing routines."""

import pandas as pd


def preprocess_demand(demand_df: pd.DataFrame) -> pd.DataFrame:
    """Preprocess demand inputs before model building.

    This placeholder currently returns a copy unchanged.
    """
    return demand_df.copy()


def preprocess_facilities(facility_df: pd.DataFrame) -> pd.DataFrame:
    """Preprocess candidate facility inputs."""
    return facility_df.copy()
