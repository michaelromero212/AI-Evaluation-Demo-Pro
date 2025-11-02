# scripts/generate_synthetic_evals.py
import os
import pandas as pd
import numpy as np
import random

random.seed(42)
np.random.seed(42)

os.makedirs("evaluations", exist_ok=True)

models = ["gpt4o", "gemini", "deepseek", "xai"]
criteria = ["accuracy", "relevance", "clarity", "creativity"]

prompts = [
    "Explain the water cycle for a 5th-grade science class.",
    "Summarize the causes of the American Civil War in 3 sentences.",
    "Write a creative story about teamwork for middle school students.",
    "Help a teacher generate math word problems about fractions.",
    "Provide feedback for a student essay on climate change.",
    "Generate quiz questions about ecosystems and biodiversity.",
    "Simplify the concept of photosynthesis for younger learners.",
    "Create an engaging warm-up question for a history lesson.",
    "Compare renewable and nonrenewable resources for high school students.",
    "Draft a parent communication message about an upcoming field trip."
]

def generate_data(model: str, n=50):
    rows = []
    for _ in range(n):
        prompt = random.choice(prompts)
        crit = random.choice(criteria)

        if model == "gpt4o": base = np.random.normal(8.8, 0.5)
        elif model == "gemini": base = np.random.normal(8.0, 0.7)
        elif model == "deepseek": base = np.random.normal(7.5, 0.9)
        else: base = np.random.normal(6.8, 1.0)

        judge = base + np.random.normal(0, 0.4)
        judge = max(0, min(10, judge))
        base = max(0, min(10, base))

        response = f"{model.upper()} response for: {prompt[:80]}..."
        rows.append({
            "model": model,
            "prompt": prompt,
            "response": response,
            "criteria": crit,
            "final_score": round(base, 2),
            "judge_score": round(judge, 2)
        })
    return pd.DataFrame(rows)

all_dfs = []
for model in models:
    df = generate_data(model)
    path = os.path.join("evaluations", f"{model}_responses.csv")
    df.to_csv(path, index=False, encoding="utf-8")
    print(f"✅ Created {path} ({len(df)} rows)")
    all_dfs.append(df)

combined = pd.concat(all_dfs, ignore_index=True)
combined.to_csv("evaluations/model_comparison.csv", index=False, encoding="utf-8")
print("✅ Created evaluations/model_comparison.csv")