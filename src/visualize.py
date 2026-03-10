"""Visualization placeholders for model outputs."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def plot_objective_trend(results_df: pd.DataFrame, output_path: Path) -> None:
    """Create a simple objective-value line plot if data is available."""
    fig, ax = plt.subplots(figsize=(6, 4))
    if "objective_value" in results_df.columns:
        ax.plot(results_df.index, results_df["objective_value"], marker="o")
        ax.set_ylabel("Objective Value")
    ax.set_title("Objective Trend")
    ax.set_xlabel("Run Index")
    fig.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path)
    plt.close(fig)
