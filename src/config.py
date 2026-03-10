"""Configuration objects for the project."""

from pydantic import BaseModel, Field


class SolverConfig(BaseModel):
    """Settings for optimization solver execution."""

    time_limit: int = Field(default=300, ge=1, description="Maximum solve time in seconds.")
    mip_gap: float = Field(default=0.01, ge=0.0, description="Relative MIP optimality gap.")


class AppConfig(BaseModel):
    """Top-level application configuration."""

    random_seed: int = Field(default=42, description="Seed for deterministic behavior.")
    solver: SolverConfig = Field(default_factory=SolverConfig)
