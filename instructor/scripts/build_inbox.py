"""Provisioning only: split the EuroSAT RGB zip into the batches that land over the workshop.

    uv run python ../../instructor/scripts/build_inbox.py EuroSAT_RGB.zip ~/mlops-data/inbox   (from a project folder)

Writes inbox/batch_01.zip ... batch_11.zip and inbox/manifest.csv (batch, file, md5,
n_images, kind). The split is deterministic: the same source zip always gives the same
batches and the same md5s, so every participant VPS gets identical bronze data.

Batch plan (see the Module 2/3/4 design tickets):
  1-2   clean, landed at provisioning (the default ~5k training images)
  3     clean, lands in Module 2 hands-on 2
  4     clean, replayed as a production window in Module 3 (control)
  5     covariate shift: haze ("new sensor"), Module 3
  6     label shift: skewed class mix ("new area of operations"), Module 3 take-home
  7     clean, lands in Module 4 (Automate)
  8-10  clean, Module 4 take-home continuous loop
  11    holdout set for Module 4's quality gate: never lands

Batch 2 also carries two planted bad images for the Module 2 silver validation rule:
one unreadable (truncated) file and one wrong-size image.
"""

import csv
import hashlib
import io
import sys
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image

N_BATCHES = 11
SEED = 2026
HOLDOUT_BATCH = 11

# Module 3 tunes these two. Rebuild the inbox after changing them.
HAZE_BATCH = 5
HAZE_ALPHA = 0.1  # 0 = untouched, 1 = white. 0.1: KS alarms clearly, accuracy drops ~10 pp (Module 3)
LABEL_SHIFT_BATCH = 6
LABEL_SHIFT_COUNTS = {"SeaLake": 900, "Forest": 900}  # the remaining classes share LABEL_SHIFT_OTHER
LABEL_SHIFT_OTHER = 600

PLANTED_BATCH = 2

# Fixed zip timestamp so batch md5s do not depend on when the inbox was built.
ZIP_DATE = (2026, 11, 25, 9, 0, 0)


def read_source(zip_path):
    """Return {class_name: [(file_name, jpeg_bytes), ...]} sorted by file name."""
    by_class = {}
    with zipfile.ZipFile(zip_path) as zf:
        for info in zf.infolist():
            parts = info.filename.strip("/").split("/")
            if info.is_dir() or len(parts) != 3 or not parts[2].endswith(".jpg"):
                continue
            by_class.setdefault(parts[1], []).append((parts[2], zf.read(info)))
    for files in by_class.values():
        files.sort()
    return dict(sorted(by_class.items()))


def plan_batches(by_class, rng):
    """Assign every image to a batch: batch 6 gets its skewed mix, the rest are stratified."""
    batches = {b: [] for b in range(1, N_BATCHES + 1)}
    remaining = {}
    for cls, files in by_class.items():
        order = rng.permutation(len(files))
        files = [files[i] for i in order]
        n_skew = LABEL_SHIFT_COUNTS.get(cls, LABEL_SHIFT_OTHER // (len(by_class) - len(LABEL_SHIFT_COUNTS)))
        batches[LABEL_SHIFT_BATCH] += [(cls, f) for f in files[:n_skew]]
        remaining[cls] = files[n_skew:]
    clean = [b for b in batches if b != LABEL_SHIFT_BATCH]
    for cls, files in remaining.items():
        # np.array_split spreads the leftovers evenly, so every clean batch has every class.
        for b, chunk in zip(clean, np.array_split(np.arange(len(files)), len(clean))):
            batches[b] += [(cls, files[i]) for i in chunk]
    return batches


def haze(jpeg_bytes, alpha):
    img = np.asarray(Image.open(io.BytesIO(jpeg_bytes)).convert("RGB"), dtype=np.float32)
    out = (img * (1 - alpha) + 230 * alpha).clip(0, 255).astype(np.uint8)
    buf = io.BytesIO()
    Image.fromarray(out).save(buf, format="JPEG", quality=95)
    return buf.getvalue()


def planted_images(by_class):
    """Two bad files that look like ordinary deliveries: one truncated, one the wrong size."""
    name, data = by_class["Highway"][0]
    truncated = ("Highway", "Highway_corrupt_1.jpg", data[: len(data) // 3])
    _, data = by_class["Residential"][0]
    big = Image.open(io.BytesIO(data)).convert("RGB").resize((120, 120))
    buf = io.BytesIO()
    big.save(buf, format="JPEG", quality=95)
    wrong_size = ("Residential", "Residential_oversize_1.jpg", buf.getvalue())
    return [truncated, wrong_size]


def write_zip(path, entries):
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_STORED) as zf:
        for cls, name, data in sorted(entries, key=lambda e: (e[0], e[1])):
            info = zipfile.ZipInfo(f"{cls}/{name}", date_time=ZIP_DATE)
            info.external_attr = 0o444 << 16
            zf.writestr(info, data)


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def kind_of(b):
    if b == HOLDOUT_BATCH:
        return "holdout"
    if b == HAZE_BATCH:
        return "haze"
    if b == LABEL_SHIFT_BATCH:
        return "label-shift"
    return "clean"


def main(src, out_dir):
    out = Path(out_dir).expanduser()
    out.mkdir(parents=True, exist_ok=True)
    by_class = read_source(src)
    batches = plan_batches(by_class, np.random.default_rng(SEED))
    lookup = {cls: dict(files) for cls, files in by_class.items()}

    rows = []
    for b, members in batches.items():
        entries = []
        for cls, (name, _) in members:
            data = lookup[cls][name]
            if b == HAZE_BATCH:
                data = haze(data, HAZE_ALPHA)
            entries.append((cls, name, data))
        if b == PLANTED_BATCH:
            entries += planted_images(by_class)
        path = out / f"batch_{b:02d}.zip"
        if path.exists():
            path.chmod(0o644)
        write_zip(path, entries)
        path.chmod(0o444)
        rows.append({"batch": b, "file": path.name, "md5": md5(path), "n_images": len(entries), "kind": kind_of(b)})
        print(f"batch {b:2d}  {len(entries):5d} images  {rows[-1]['kind']:11s}  {rows[-1]['md5']}")

    with open(out / "manifest.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["batch", "file", "md5", "n_images", "kind"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {len(rows)} batches and manifest.csv to {out}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
