# Two-Stage Robust Location-Allocation (Python + Gurobi)

本仓库目前提供一个可运行的工程骨架，便于后续逐步填充两阶段鲁棒选址-指派模型业务逻辑。

## 项目结构

```text
.
├── data/
├── outputs/
├── scripts/
│   ├── run_full_model.py
│   └── run_stage1.py
├── src/
│   ├── config.py
│   ├── data_loader.py
│   ├── model_stage1.py
│   ├── model_stage2.py
│   ├── paths.py
│   ├── postprocess.py
│   ├── preprocess.py
│   ├── scenario_builder.py
│   ├── sets_builder.py
│   ├── solver.py
│   ├── utils.py
│   └── visualize.py
└── tests/
    └── test_smoke.py
```

## 环境安装

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 运行方式

### 1) 仅运行第一阶段流程

```bash
python scripts/run_stage1.py
```

运行后将在 `outputs/stage1_results.csv` 生成占位结果文件。

### 2) 运行完整两阶段占位流程

```bash
python scripts/run_full_model.py
```

运行后将在 `outputs/full_model_results.csv` 生成占位结果文件。

## 测试

```bash
pytest -q
```

> 当前仅包含最小 smoke test，用于保证工程骨架可导入、可执行。
