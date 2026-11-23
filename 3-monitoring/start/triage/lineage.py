"""Collect the lineage of a run: code, data, environment."""

import hashlib
import os
import platform
import subprocess
from pathlib import Path

import torch

from triage.data import data_version


def _git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout.strip()


def code_version():
    """(commit, dirty, path). Dirty and path are about this project folder only, not the whole repo.
    Without a Git checkout (e.g. in a container), read GIT_COMMIT / GIT_DIRTY / GIT_PATH."""
    try:
        dirty = bool(_git("status", "--porcelain", "--untracked-files=no", "--", "."))
        return _git("rev-parse", "HEAD"), str(dirty).lower(), _git("rev-parse", "--show-prefix").rstrip("/")
    except (OSError, subprocess.CalledProcessError):
        env = os.environ.get
        return env("GIT_COMMIT", "unknown"), env("GIT_DIRTY", "unknown"), env("GIT_PATH", "unknown")


def collect():
    """Lineage tags for a run. Call it from the project folder after `make data`."""
    data = data_version()
    lock = Path("uv.lock")
    commit, dirty, path = code_version()
    return {
        "git.commit": commit,
        "git.dirty": dirty,
        "git.path": path,
        "data.batches": ",".join(str(b) for b in data["batches"]),
        "data.bronze_manifest_md5": data["bronze_manifest_md5"],
        "data.pipeline_commit": data["pipeline_commit"] + ("-dirty" if data["pipeline_dirty"] else ""),
        "data.gold_sha256": data["gold_sha256"],
        "env.uv_lock_sha256": hashlib.sha256(lock.read_bytes()).hexdigest() if lock.exists() else "none",
        "env.python": platform.python_version(),
        "env.torch": torch.__version__,
    }
