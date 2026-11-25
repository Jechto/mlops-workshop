"""Step 1: verify the bronze layer before anything is derived from it."""

from pipeline.common import BRONZE, SELECTED_BATCHES, md5sum, read_manifest


def verify():
    """Check the landed batches against the bronze manifest. Returns the rows of the batches to use."""
    all_rows = read_manifest(BRONZE / "manifest.csv")
    if not all_rows:
        raise SystemExit(f"no batches have landed in {BRONZE}; run `make land BATCH=1` first")
    rows = all_rows
    if SELECTED_BATCHES:
        missing = SELECTED_BATCHES - {row["batch"] for row in all_rows}
        if missing:
            raise SystemExit(f"batches {sorted(missing)} have not landed")
        rows = [row for row in all_rows if row["batch"] in SELECTED_BATCHES]

    # TODO (a): bronze must be exactly what landed. For every row in the manifest, compute
    # the md5 of BRONZE / row["file"] (md5sum() is imported above) and compare it with
    # row["md5"]. On a mismatch, refuse: raise SystemExit with a message that names the file.
    for row in rows:
        if md5sum(BRONZE / row["file"]) != row["md5"]:
            raise SystemExit(f"bronze file {row['file']} does not match the manifest md5: refusing")

    unlisted = {p.name for p in BRONZE.glob("*.zip")} - {row["file"] for row in all_rows}
    if unlisted:
        raise SystemExit(f"files in bronze that are not in the manifest: {sorted(unlisted)}")

    print(f"bronze: {len(rows)} batches verified against the manifest")
    return rows
