"""Replay a batch through the service, as production traffic: images only, no labels.

    uv run python -m triage.traffic 4        # or: make traffic BATCH=4

The tiles are sent in shuffled order, with a few malformed requests mixed in (as real clients
send). Afterwards the time span is recorded as a new production window in
~/mlops-data/monitoring/windows/, together with the receipt: which request id was which tile. The
receipt is what lets the labels be matched to the predictions when they arrive later.
"""

import argparse
import io
import json
import random
import time

import requests
from PIL import Image

from triage.window import WINDOWS, read_batch, windows

MALFORMED_EVERY = 150  # roughly one malformed request per 150 tiles


def malformed(rng):
    """Requests a real client sends by mistake: not an image, a cut-off image, the wrong size."""
    kind = rng.choice(["text", "truncated", "oversize"])
    if kind == "text":
        return b"tile not available, try again later\n"
    img = Image.new("RGB", (64, 64) if kind == "truncated" else (256, 256), (90, 110, 70))
    buf = io.BytesIO()
    img.save(buf, format="JPEG")
    data = buf.getvalue()
    return data[: len(data) // 2] if kind == "truncated" else data


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("batch", type=int)
    parser.add_argument("--url", default="http://localhost:8000")
    parser.add_argument("--limit", type=int, default=None, help="send only the first N tiles")
    args = parser.parse_args()

    tiles = read_batch(args.batch)
    rng = random.Random(args.batch)
    rng.shuffle(tiles)
    tiles = tiles[: args.limit]

    session = requests.Session()
    try:
        health = session.get(f"{args.url}/health", timeout=5).json()
    except requests.ConnectionError:
        raise SystemExit(f"no service at {args.url}: start it with `make serve`") from None

    receipt, errors, versions = {}, 0, set()
    started = time.time()
    for i, (member, data) in enumerate(tiles, 1):
        if i % MALFORMED_EVERY == 0:
            r = session.post(f"{args.url}/predict", files={"file": ("tile.jpg", malformed(rng), "image/jpeg")})
            errors += r.status_code != 200
        # A neutral file name: the service must not see the class in it.
        r = session.post(f"{args.url}/predict", files={"file": ("tile.jpg", data, "image/jpeg")})
        if r.status_code == 200:
            answer = r.json()
            receipt[answer["id"]] = member
            versions.add(answer["model_version"])
        else:
            errors += 1
        if i % 500 == 0 or i == len(tiles):
            print(f"  {i:5d}/{len(tiles)} tiles sent, {errors} rejected", flush=True)
    ended = time.time()

    WINDOWS.mkdir(parents=True, exist_ok=True)
    name = f"window-{len(windows()) + 1:03d}"
    window = {
        "window": name,
        "started": started,
        "ended": ended,
        "source": f"batch {args.batch}",  # known to the facilitator, not to the service
        "model_version": sorted(versions),
        "answered": len(receipt),
        "rejected": errors,
        "receipt": receipt,
    }
    (WINDOWS / f"{name}.json").write_text(json.dumps(window, indent=1))
    print(f"{name}: {len(receipt)} answered, {errors} rejected, {ended - started:.0f} s, "
          f"model version {health['model_version']}")
    print("next: `make drift` compares this window with the model version's reference data")


if __name__ == "__main__":
    main()
