# scripts/evaluate_models.py
import os
import pandas as pd
from scripts.judges import judge_accuracy, judge_clarity, judge_tone, combined_score
from scripts.config_loader import load_local_config

LOCAL_EVAL_PATH, LOCAL_EVAL_ENCODING = load_local_config()

def evaluate_single_df(df, reference_text="water cycle"):
    # If df already contains scores, we still compute judge-based scores for demo
    df = df.copy()
    df["auto_accuracy"] = df["response"].apply(lambda r: judge_accuracy(r, reference_text))
    df["auto_clarity"] = df["response"].apply(judge_clarity)
    df["auto_tone"] = df["response"].apply(judge_tone)
    df["auto_combined"] = df.apply(lambda r: combined_score(r.auto_accuracy, r.auto_clarity, r.auto_tone), axis=1)
    return df

def run_all_evaluations(base_dir="evaluations"):
    # Read all model CSVs (if they exist)
    rows = []
    for fname in os.listdir(base_dir):
        if fname.endswith("_responses.csv"):
            path = os.path.join(base_dir, fname)
            df = pd.read_csv(path, encoding="utf-8")
            model_name = fname.replace("_responses.csv", "")
            df["model"] = model_name
            rows.append(evaluate_single_df(df))
    if not rows:
        raise FileNotFoundError("No model CSVs found in evaluations/. Run generate_synthetic_evals.py first.")
    combined = pd.concat(rows, ignore_index=True)
    # Save combined to either local path (config) or default model_comparison
    combined.to_csv(LOCAL_EVAL_PATH, index=False, encoding=LOCAL_EVAL_ENCODING)
    print(f"Saved evaluated combined CSV to: {LOCAL_EVAL_PATH}")
    return combined

if __name__ == "__main__":
    run_all_evaluations()