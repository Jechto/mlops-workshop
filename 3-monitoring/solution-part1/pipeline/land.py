"""Land one batch from the inbox into the bronze layer: copy it, make it read-only, record it.

    uv run python -m pipeline.land 3        # or: make land BATCH=3
    uv run python -m pipeline.land all      # every batch up to 10 (the full dataset)
"""

import csv
import shutil
import sys

from pipeline.common import (
    BRONZE, HOLDOUT_BATCH, INBOX, LAST_LANDABLE_BATCH, MANIFEST_FIELDS, md5sum, read_manifest,
)


def land(batch):
    if batch == HOLDOUT_BATCH:
        sys.exit(f"refusing to land batch {batch}: it is the holdout set and must never be trained on")
    if not 1 <= batch <= LAST_LANDABLE_BATCH:
        sys.exit(f"no such batch: {batch} (batches 1-{LAST_LANDABLE_BATCH} can land)")

    inbox = {row["batch"]: row for row in read_manifest(INBOX / "manifest.csv")}
    if batch not in inbox:
        sys.exit(f"batch {batch} is not in the inbox ({INBOX})")
    row = inbox[batch]
    landed = {r["batch"] for r in read_manifest(BRONZE / "manifest.csv")}
    if batch in landed:
        sys.exit(f"batch {batch} has already landed; bronze is append-only")

    src = INBOX / row["file"]
    if md5sum(src) != row["md5"]:
        sys.exit(f"{src} does not match its inbox md5; refusing to land a damaged delivery")

    BRONZE.mkdir(parents=True, exist_ok=True)
    dst = BRONZE / row["file"]
    shutil.copyfile(src, dst)
    dst.chmod(0o444)

    manifest = BRONZE / "manifest.csv"
    new = not manifest.exists()
    if not new:
        manifest.chmod(0o644)
    with open(manifest, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=MANIFEST_FIELDS)
        if new:
            writer.writeheader()
        writer.writerow({k: row[k] for k in MANIFEST_FIELDS})
    manifest.chmod(0o444)
    print(f"landed batch {batch} ({row['n_images']} images, md5 {row['md5']}) in {BRONZE}")


def status():
    landed = {r["batch"] for r in read_manifest(BRONZE / "manifest.csv")}
    print(f"bronze: {BRONZE}\ninbox:  {INBOX}\n")
    for row in read_manifest(INBOX / "manifest.csv"):
        b = row["batch"]
        state = "landed" if b in landed else ("holdout, never lands" if b == HOLDOUT_BATCH else "waiting")
        print(f"  batch {b:2d}  {int(row['n_images']):5d} images  {state}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] == "status":
        status()
    elif sys.argv[1] == "all":
        landed = {r["batch"] for r in read_manifest(BRONZE / "manifest.csv")}
        for b in range(1, LAST_LANDABLE_BATCH + 1):
            if b not in landed:
                land(b)
    else:
        land(int(sys.argv[1]))
