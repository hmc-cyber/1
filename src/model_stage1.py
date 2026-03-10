"""First-stage robust location model placeholder."""

from typing import Any


def build_stage1_model(index_sets: dict[str, Any], parameters: dict[str, Any]) -> dict[str, Any]:
    """Create first-stage model structure.

    Returns a lightweight dictionary placeholder instead of a full Gurobi model.
    """
    return {
        "name": "stage1_model",
        "index_sets": index_sets,
        "parameters": parameters,
    }
