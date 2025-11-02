# scripts/config_loader.py
"""
Searches upward for config_local.py or uses environment variables and falls back
to a project-relative path. Also supports downloading a CSV from a LOCAL_EVAL_URL.
Returns (resolved_path, encoding). If the resolved_path is a URL, it downloads the
file to a temporary local file and returns that path.
"""
import os
import sys
import pathlib
import tempfile
import requests

def find_repo_root(max_up=8):
    p = pathlib.Path.cwd()
    for _ in range(max_up):
        if (p / "config_local.py").exists() or (p / "evaluations").exists():
            return str(p)
        if p.parent == p:
            break
        p = p.parent
    return str(pathlib.Path.cwd())

def load_local_config():
    repo_root = find_repo_root()
    if repo_root not in sys.path:
        sys.path.insert(0, repo_root)

    # Defaults
    default_rel = os.path.join(repo_root, "evaluations", "model_comparison.csv")
    default_encoding = "utf-8"

    # Try import config_local if present
    LOCAL_EVAL_PATH = None
    LOCAL_EVAL_ENCODING = None
    LOCAL_EVAL_URL = None

    try:
        from config_local import LOCAL_EVAL_PATH as _p, LOCAL_EVAL_ENCODING as _e, LOCAL_EVAL_URL as _u
        LOCAL_EVAL_PATH = _p if _p else None
        LOCAL_EVAL_ENCODING = _e if _e else default_encoding
        LOCAL_EVAL_URL = _u if _u else None
    except Exception:
        # import failed: no config_local on this machine. Continue with env vars or defaults.
        LOCAL_EVAL_PATH = os.getenv("LOCAL_EVAL_PATH", None)
        LOCAL_EVAL_ENCODING = os.getenv("LOCAL_EVAL_ENCODING", default_encoding)
        LOCAL_EVAL_URL = os.getenv("LOCAL_EVAL_URL", None)

    # Priority: LOCAL_EVAL_PATH (local absolute) -> LOCAL_EVAL_URL (download) -> default_rel
    if LOCAL_EVAL_PATH:
        return LOCAL_EVAL_PATH, LOCAL_EVAL_ENCODING

    if LOCAL_EVAL_URL:
        # Download to temp file and return that path
        try:
            resp = requests.get(LOCAL_EVAL_URL, timeout=20)
            resp.raise_for_status()
            suffix = ".csv"
            fd, tmp_path = tempfile.mkstemp(suffix=suffix)
            with os.fdopen(fd, "wb") as f:
                f.write(resp.content)
            return tmp_path, LOCAL_EVAL_ENCODING
        except Exception as e:
            print(f"Warning: failed to download LOCAL_EVAL_URL ({LOCAL_EVAL_URL}): {e}. Falling back.")
            # fallback to default

    return default_rel, default_encoding