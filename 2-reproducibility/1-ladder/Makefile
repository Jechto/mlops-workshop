# The running example's tasks. Run them from this folder.
# `make help` lists them. The data locations can be overridden: make data MLOPS_DATA=/somewhere/else

MLOPS_DATA ?= $(HOME)/mlops-data
BRONZE  ?= $(MLOPS_DATA)/bronze
INBOX   ?= $(MLOPS_DATA)/inbox
CONFIG  ?= configs/train.yaml
ARGS    ?=
BATCHES ?=
export MLOPS_DATA BRONZE INBOX BATCHES
# Acting as if air-gapped: MLflow must not phone home.
export MLFLOW_DISABLE_TELEMETRY := true
export DO_NOT_TRACK := true

# Whichever Python environment happens to be in .venv. (Rung 3 replaces this line.)
PY := uv run --locked --offline python

.PHONY: help land land-all batches data train mlflow clean-data

help:  ## list the targets
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-10s %s\n", $$1, $$2}'

land:  ## land one batch from the inbox into bronze: make land BATCH=3
	@test -n "$(BATCH)" || (echo "usage: make land BATCH=n" && exit 1)
	$(PY) -m pipeline.land $(BATCH)

land-all:  ## land every batch up to 10 (the full dataset; 11 is the holdout set)
	$(PY) -m pipeline.land all

batches:  ## show which batches have landed and which are waiting
	@$(PY) -m pipeline.land status

data:  ## run the data pipeline: verify bronze -> silver -> gold -> data check (BATCHES=1,2 to pick batches)
	$(PY) -m pipeline

train:  ## train on gold and log the run to MLflow: make train ARGS="train.lr=0.01"
	$(PY) train.py --config $(CONFIG) $(ARGS)

mlflow:  ## start the MLflow server at http://localhost:5000 (leave it running)
	@mkdir -p $(MLOPS_DATA)/mlflow
	@# One web worker and no GenAI job runners: about 0.5 GB instead of 2.2 GB of RAM.
	MLFLOW_SERVER_ENABLE_JOB_EXECUTION=false $(PY) -m mlflow server --host 127.0.0.1 --port 5000 --workers 1 \
		--backend-store-uri sqlite:///$(MLOPS_DATA)/mlflow/mlflow.db \
		--artifacts-destination $(MLOPS_DATA)/mlflow/artifacts

clean-data:  ## delete the derived layers (silver, gold); bronze is never touched
	rm -rf data/silver data/gold
