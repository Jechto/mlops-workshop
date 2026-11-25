"""Step 2: bronze -> silver. Decode every image and keep only the ones that pass validation."""

import io
import os
import zipfile

import numpy as np
from PIL import Image

from pipeline.common import BRONZE, CLASSES, IMAGE_SHAPE, SILVER


def build(rows):
    """Decode the batches listed in `rows` (from bronze.verify)."""
    wanted = {row["file"] for row in rows}
    ids, images, labels, rejected = [], [], [], []
    for name in os.listdir(BRONZE):  # whatever order the file system gives us
        if name not in wanted:
            continue
        with zipfile.ZipFile(BRONZE / name) as zf:
            for member in zf.namelist():
                image_id = f"{name.removesuffix('.zip')}/{member}"
                try:
                    img = np.asarray(Image.open(io.BytesIO(zf.read(member))).convert("RGB"))
                except OSError as err:  # unreadable or truncated file
                    rejected.append(f"{image_id}\tunreadable: {err}")
                    continue

                # TODO (b): a validation rule. The model needs every image to be IMAGE_SHAPE
                # (64 x 64 x 3). If img.shape is anything else, add a line to `rejected`
                # (like the one above) and skip the image.
                if img.shape != IMAGE_SHAPE:
                    rejected.append(f"{image_id}\twrong shape: {img.shape}, expected {IMAGE_SHAPE}")
                    continue

                ids.append(image_id)
                images.append(img)
                labels.append(CLASSES.index(member.split("/")[0]))

    SILVER.mkdir(parents=True, exist_ok=True)
    np.save(SILVER / "images.npy", np.stack(images))
    np.save(SILVER / "labels.npy", np.array(labels, dtype=np.int64))
    (SILVER / "ids.txt").write_text("\n".join(ids) + "\n")
    (SILVER / "rejected.txt").write_text("".join(r + "\n" for r in rejected))
    print(f"silver: {len(ids)} images kept, {len(rejected)} rejected (see {SILVER / 'rejected.txt'})")
