"""Post-processing for optimization results."""

from pathlib import Path

import pandas as pd


def results_to_frame(result: dict) -> pd.DataFrame:
    """Convert solver result dictionary to a single-row DataFrame."""
    return pd.DataFrame([result])


def save_results_csv(result_df: pd.DataFrame, output_path: Path) -> None:
    """Save formatted results to CSV."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    result_df.to_csv(output_path, index=False)
