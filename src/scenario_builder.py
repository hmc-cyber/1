"""Scenario generation for robust optimization."""

from typing import Any

import pandas as pd


def build_scenarios(base_demand: pd.DataFrame, n_scenarios: int) -> list[dict[str, Any]]:
    """Build demand uncertainty scenarios.

    Args:
        base_demand: Baseline demand table.
        n_scenarios: Number of scenarios to create.

    Returns:
        List of scenario dictionaries.
    """
    scenarios: list[dict[str, Any]] = []
    for index in range(n_scenarios):
        scenarios.append({"scenario_id": index, "demand": base_demand.copy()})
    return scenarios
