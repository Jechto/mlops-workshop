"""Run the whole data pipeline: uv run python -m pipeline   (or: make data)"""

from pipeline import bronze, check, gold, silver

rows = bronze.verify()
silver.build(rows)
gold.build()
check.check(rows)
