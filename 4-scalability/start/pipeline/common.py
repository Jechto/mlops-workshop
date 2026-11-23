"""Shared pieces of the data pipeline: locations, class names, hashing, manifests."""

import csv
import hashlib
import os
import subprocess
from pathlib import Path

CLASSES = [
    "AnnualCrop", "Forest", "HerbaceousVegetation", "Highway", "Industrial",
    "Pasture", "PermanentCrop", "Residential", "River", "SeaLake",
]
IMAGE_SHAPE = (64, 64, 3)
HOLDOUT_BATCH = 11  # Module 4's holdout set: never lands in bronze
LAST_LANDABLE_BATCH = 10

MLOPS_DATA = Path(os.environ.get("MLOPS_DATA", "~/mlops-data")).expanduser()
BRONZE = Path(os.environ.get("BRONZE", MLOPS_DATA / "bronze")).expanduser()
INBOX = Path(os.environ.get("INBOX", MLOPS_DATA / "inbox")).expanduser()
# make data BATCHES=1,2 rebuilds silver and gold from just those batches (default: every landed batch).
SELECTED_BATCHES = {int(b) for b in os.environ.get("BATCHES", "").replace(" ", "").split(",") if b}
SILVER = Path("data/silver")
GOLD = Path("data/gold")
MANIFEST_FIELDS = ["batch", "file", "md5", "n_images", "kind"]


def md5sum(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def read_manifest(path):
    if not Path(path).exists():
        return []
    with open(path, newline="") as f:
        return [dict(row, batch=int(row["batch"])) for row in csv.DictReader(f)]


def manifest_md5(rows):
    """md5 of the manifest lines for exactly these batches: the identity of the bronze input."""
    lines = "".join(f"{r['batch']},{r['file']},{r['md5']}\n" for r in sorted(rows, key=lambda r: r["batch"]))
    return hashlib.md5(lines.encode()).hexdigest()


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout.strip()


def pipeline_version():
    """The commit that last touched pipeline/, and whether pipeline/ has uncommitted changes."""
    here = Path(__file__).parent
    commit = git("log", "-1", "--format=%H", "--", str(here)) or "uncommitted"
    dirty = bool(git("status", "--porcelain", "--", str(here)))
    return commit, dirty
