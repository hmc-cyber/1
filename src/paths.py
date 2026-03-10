"""Project path utilities."""

from pathlib import Path


PROJECT_ROOT: Path = Path(__file__).resolve().parents[1]
DATA_DIR: Path = PROJECT_ROOT / "data"
OUTPUTS_DIR: Path = PROJECT_ROOT / "outputs"
SCRIPTS_DIR: Path = PROJECT_ROOT / "scripts"


def ensure_directories() -> None:
    """Create runtime directories if they do not exist."""
    for directory in (DATA_DIR, OUTPUTS_DIR):
        directory.mkdir(parents=True, exist_ok=True)
