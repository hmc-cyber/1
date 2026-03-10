"""Data loading helpers."""

from pathlib import Path

import pandas as pd


def load_excel_table(file_path: Path, sheet_name: str) -> pd.DataFrame:
    """Load a table from an Excel file.

    Args:
        file_path: Path to the Excel workbook.
        sheet_name: Sheet containing tabular data.

    Returns:
        A pandas DataFrame with the sheet contents.
    """
    return pd.read_excel(file_path, sheet_name=sheet_name)


def load_csv_table(file_path: Path) -> pd.DataFrame:
    """Load a table from a CSV file."""
    return pd.read_csv(file_path)
