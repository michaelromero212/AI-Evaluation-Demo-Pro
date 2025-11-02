# scripts/triage_feedback.py
import os
import pandas as pd
from scripts.config_loader import load_local_config

LOCAL_EVAL_PATH, LOCAL_EVAL_ENCODING = load_local_config()

def triage_thresholds(df, final_thresh=7.0, judge_thresh=7.0):
    flagged = df[(df["final_score"] < final_thresh) | (df["judge_score"] < judge_thresh)]
    return flagged

def summarize_flagged(flagged):
    if flagged.empty:
        print("No flagged responses.")
        return None
    summary = flagged.groupby(["model", "criteria"]).size().reset_index(name="count").sort_values("count", ascending=False)
    print("Flagged summary (by model & criteria):")
    print(summary.to_string(index=False))
    return summary

def run_trige():
    if not os.path.exists(LOCAL_EVAL_PATH):
        raise FileNotFoundError(f"Evaluation CSV not found at {LOCAL_EVAL_PATH}")
    df = pd.read_csv(LOCAL_EVAL_PATH, encoding=LOCAL_EVAL_ENCODING)
    flagged = triage_thresholds(df)
    summary = summarize_flagged(flagged)
    # Save flagged
    flagged_path = os.path.join(os.path.dirname(LOCAL_EVAL_PATH), "flagged_responses.csv")
    flagged.to_csv(flagged_path, index=False, encoding=LOCAL_EVAL_ENCODING)
    print(f"Saved flagged responses to {flagged_path}")
    return flagged, summary

if __name__ == "__main__":
    run_trige()