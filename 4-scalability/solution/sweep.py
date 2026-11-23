"""Run the fixed configurations in configs/sweep.yaml, JOBS at a time with THREADS threads each.

    make sweep JOBS=1 THREADS=4     # one run at a time, 4 threads each
    make sweep JOBS=4 THREADS=1     # four runs at once, 1 thread each

Each run is an ordinary `train.py` run, logged to MLflow with its lineage. At the end the
sweep prints its wall-clock time and runs per minute.
"""

import argparse
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

from triage.config import load_config
from triage.registry import ensure_experiment

LOGS = Path("data/sweep-logs")
MAX_JOBS = 4  # each run peaks at about 1 GB of RAM; the VPS has 7.8 GB and no swap


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--sweep", default="configs/sweep.yaml")
    parser.add_argument("--config", default="configs/train.yaml")
    args = parser.parse_args()

    cpus = os.cpu_count()
    if args.jobs > MAX_JOBS or args.jobs * args.threads > max(cpus, MAX_JOBS):
        sys.exit(f"refusing JOBS={args.jobs} THREADS={args.threads}: that is {args.jobs * args.threads} threads "
                 f"on {cpus} CPUs, and about {args.jobs * 1.0:.0f} GB of RAM on a machine with no swap.\n"
                 "This one is a thought question: what would happen?")

    spec = yaml.safe_load(Path(args.sweep).read_text())
    runs = [spec.get("shared", []) + list(r) + [f"threads={args.threads}"] for r in spec["runs"]]
    LOGS.mkdir(parents=True, exist_ok=True)
    cfg = load_config(args.config, spec.get("shared", []))
    ensure_experiment(cfg.mlflow.tracking_uri, cfg.mlflow.experiment)

    def run(i, overrides):
        t0 = time.time()
        with open(LOGS / f"run-{i}.log", "w") as log:
            code = subprocess.call([sys.executable, "train.py", "--config", args.config, *overrides],
                                   stdout=log, stderr=subprocess.STDOUT)
        took = time.time() - t0
        status = "ok" if code == 0 else f"FAILED (see {LOGS / f'run-{i}.log'})"
        print(f"  run {i}  {' '.join(overrides[:-1]):55s} {took:5.0f}s  {status}", flush=True)
        return code

    print(f"sweep: {len(runs)} runs, JOBS={args.jobs} THREADS={args.threads}", flush=True)
    start = time.time()
    with ThreadPoolExecutor(args.jobs) as pool:
        codes = list(pool.map(run, range(1, len(runs) + 1), runs))
    wall = time.time() - start

    print(f"\nJOBS={args.jobs} THREADS={args.threads}: {len(runs)} runs in {wall:.0f} s wall-clock, "
          f"{len(runs) / wall * 60:.2f} runs per minute")
    sys.exit(max(codes))


if __name__ == "__main__":
    main()
