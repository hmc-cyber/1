"""Smoke tests for project skeleton."""

from src.model_stage1 import build_stage1_model
from src.solver import solve_model


def test_stage1_solver_smoke() -> None:
    """Ensure the placeholder solver returns expected keys."""
    model = build_stage1_model(index_sets={}, parameters={})
    result = solve_model(model)
    assert result["status"] == "NOT_IMPLEMENTED"
    assert result["model_name"] == "stage1_model"
