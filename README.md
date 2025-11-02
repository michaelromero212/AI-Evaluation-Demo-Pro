# AI Evaluation Demo Pro

A small, reproducible LLM evaluation toolkit that simulates a Trust & Safety / Quality workflow for educational LLM outputs.

## Setup

Create a virtual environment and install dependencies:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

1. Generate synthetic evaluation data:

```bash
python scripts/generate_synthetic_evals.py
```

2. Run automated scoring pipeline:

```bash
python scripts/evaluate_models.py
```

3. Triage low-quality outputs:

```bash
python scripts/triage_feedback.py
```

4. View the evaluation dashboard:

```bash
jupyter notebook notebooks/evaluation_dashboard.ipynb
```

## Configuration

Create a `config_local.py` file (ignored by git) if you want to:
- Point to an absolute path for CSVs outside the repo
- Provide a LOCAL_EVAL_URL to pull a CSV from a private URL
- Specify a custom encoding

If neither are present, the project falls back to using `evaluations/model_comparison.csv`.