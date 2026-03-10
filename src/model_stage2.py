"""Second-stage assignment model placeholder."""

from typing import Any


def build_stage2_model(first_stage_solution: dict[str, Any], scenario: dict[str, Any]) -> dict[str, Any]:
    """Create second-stage recourse model structure for one scenario."""
    return {
        "name": "stage2_model",
        "first_stage_solution": first_stage_solution,
        "scenario": scenario,
    }
