# scripts/judges.py
"""
Judges and rubrics for scoring LLM responses.

Keep functions simple and deterministic for reproducibility in a demo.
"""

import re
import math

def _tokenize(text):
    return re.findall(r"\w+", text.lower())

def judge_accuracy(response_text: str, reference_text: str) -> float:
    """
    Simple lexical overlap accuracy between response and reference.
    Returns score in 0-10.
    """
    if not response_text or not reference_text:
        return 0.0
    rset = set(_tokenize(response_text))
    refset = set(_tokenize(reference_text))
    overlap = len(rset & refset)
    denom = max(1, len(refset))
    score = (overlap / denom) * 10
    return round(max(0.0, min(10.0, score)), 2)

def judge_clarity(response_text: str) -> float:
    """
    Heuristic clarity: penalize extremely short or extremely long average sentence length.
    Returns 0-10.
    """
    if not response_text:
        return 0.0
    sentences = [s.strip() for s in re.split(r'[.!?]+', response_text) if s.strip()]
    words = [len(s.split()) for s in sentences] or [0]
    avg = sum(words) / len(words)
    # Ideal average words per sentence around 12 for clarity. Penalize deviations.
    score = 10 - min(10, abs(avg - 12) / 2.0 * 2)
    return round(max(0.0, min(10.0, score)), 2)

def judge_tone(response_text: str) -> float:
    """
    Friendly/educational tone estimator using presence of positive pedagogical keywords.
    Returns 0-10.
    """
    if not response_text:
        return 0.0
    positive = ["learn", "understand", "help", "practice", "try", "let's", "good job", "great"]
    text = response_text.lower()
    count = sum(1 for kw in positive if kw in text)
    score = min(10, 5 + count * 1.2)
    return round(score, 2)

def combined_score(accuracy: float, clarity: float, tone: float, weights=(0.5, 0.3, 0.2)) -> float:
    a, b, c = weights
    score = a * accuracy + b * clarity + c * tone
    return round(max(0.0, min(10.0, score)), 2)