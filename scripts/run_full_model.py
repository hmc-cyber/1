"""Run full two-stage placeholder workflow."""

from pathlib import Path
import sys

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.model_stage1 import build_stage1_model
from src.model_stage2 import build_stage2_model
from src.paths import OUTPUTS_DIR, ensure_directories
from src.postprocess import results_to_frame, save_results_csv
from src.scenario_builder import build_scenarios
from src.solver import solve_model
from src.utils import setup_logging


def main() -> None:
    """Execute a minimal two-stage workflow with mock scenario data."""
    setup_logging()
    ensure_directories()

    base_demand = pd.DataFrame({"customer_id": [1, 2], "demand": [10.0, 12.0]})
    scenarios = build_scenarios(base_demand=base_demand, n_scenarios=2)

    stage1_model = build_stage1_model(index_sets={}, parameters={})
    stage1_result = solve_model(stage1_model)

    combined_results: list[dict] = [dict(stage1_result)]
    for scenario in scenarios:
        stage2_model = build_stage2_model(first_stage_solution=stage1_result, scenario=scenario)
        stage2_result = solve_model(stage2_model)
        stage2_result["scenario_id"] = scenario["scenario_id"]
        combined_results.append(dict(stage2_result))

    result_df = results_to_frame({"status": "COMPLETED", "records": len(combined_results)})
    save_results_csv(result_df, OUTPUTS_DIR / "full_model_results.csv")


if __name__ == "__main__":
    main()
