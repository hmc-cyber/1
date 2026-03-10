"""Run only the first-stage model placeholder pipeline."""

from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.model_stage1 import build_stage1_model
from src.paths import OUTPUTS_DIR, ensure_directories
from src.postprocess import results_to_frame, save_results_csv
from src.solver import solve_model
from src.utils import setup_logging


def main() -> None:
    """Execute a minimal first-stage workflow."""
    setup_logging()
    ensure_directories()

    model = build_stage1_model(index_sets={}, parameters={})
    result = solve_model(model)
    result_df = results_to_frame(result)
    save_results_csv(result_df, OUTPUTS_DIR / "stage1_results.csv")


if __name__ == "__main__":
    main()
