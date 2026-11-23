# The running example's tasks. Run them from this folder.
# `make help` lists them. The data locations can be overridden: make data MLOPS_DATA=/somewhere/else

MLOPS_DATA ?= $(HOME)/mlops-data
BRONZE  ?= $(MLOPS_DATA)/bronze
INBOX   ?= $(MLOPS_DATA)/inbox
CONFIG  ?= configs/train.yaml
ARGS    ?=
BATCHES ?=
# Module 3's production windows are shared by every project folder, like the data.
MONITORING ?= $(MLOPS_DATA)/monitoring
export MLOPS_DATA BRONZE INBOX BATCHES MONITORING
# Acting as if air-gapped: MLflow must not phone home.
export MLFLOW_DISABLE_TELEMETRY := true
export DO_NOT_TRACK := true
export MLFLOW_DISABLE_AGENT_HINT := 1

PY := uv run --locked --offline python

.PHONY: help land land-all batches data train mlflow clean-data serve stop logs traffic drift labels sweep hpo optuna-dashboard check retrain production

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

# --- Module 3: monitoring ---------------------------------------------------------------------
MODEL_VERSION ?= latest
WINDOW ?=
COMPOSE := HOST_UID=$$(id -u) HOST_GID=$$(id -g) MODEL_VERSION=$(MODEL_VERSION) docker compose

serve:  ## start the service (http://localhost:8000/docs) and Prometheus (http://localhost:9090)
	@mkdir -p $(MONITORING)
	$(COMPOSE) up -d --build
	@echo "waiting for the service to load the model ..."
	@for i in $$(seq 60); do curl -sf localhost:8000/health && echo && exit 0; sleep 2; done; \
		echo "the service did not come up: look at \`make logs\`"; exit 1

stop:  ## stop the service and Prometheus
	$(COMPOSE) down

logs:  ## show the service's log
	$(COMPOSE) logs --tail 50 api

traffic:  ## replay a batch through the service, without labels: make traffic BATCH=4
	@test -n "$(BATCH)" || (echo "usage: make traffic BATCH=n" && exit 1)
	$(PY) -m triage.traffic $(BATCH)

drift:  ## compare the latest production window with reference data (WINDOW=window-001 for another)
	$(PY) -m triage.drift $(if $(WINDOW),--window $(WINDOW))

labels:  ## the labels of a batch arrive late: grade its window: make labels BATCH=5
	@test -n "$(BATCH)" || (echo "usage: make labels BATCH=n" && exit 1)
	$(PY) -m triage.labels $(BATCH)

# ---- Module 4: scalability -------------------------------------------------------------
JOBS      ?= 1
THREADS   ?= 4
WORKERS   ?= 4
TRIALS    ?= 16
CANDIDATE ?= latest
TOLERANCE ?= 0.02
OPTUNA_DB ?= $(MLOPS_DATA)/optuna/optuna.db

sweep:  ## run the 4 configs in configs/sweep.yaml: make sweep JOBS=4 THREADS=1
	$(PY) sweep.py --jobs $(JOBS) --threads $(THREADS) --config $(CONFIG)

hpo:  ## hyperparameter optimisation: make hpo WORKERS=4 TRIALS=16 (needs make mlflow)
	OPTUNA_STORAGE=sqlite:///$(OPTUNA_DB) $(PY) hpo.py --workers $(WORKERS) --trials $(TRIALS) --config $(CONFIG) $(ARGS)

optuna-dashboard:  ## the Optuna dashboard at http://localhost:8080 (leave it running)
	@mkdir -p $(dir $(OPTUNA_DB))
	uv run --locked --offline optuna-dashboard sqlite:///$(OPTUNA_DB) --host 127.0.0.1 --port 8080

check:  ## the CI pipeline: unit tests -> data contract -> smoke-train -> quality gate
	@echo "== 1/4 unit tests" && $(PY) -m pytest -q -p no:cacheprovider tests/test_units.py
	@echo "== 2/4 data contract" && $(PY) -m pytest -q -p no:cacheprovider tests/test_data_contract.py
	@echo "== 3/4 smoke-train" && $(PY) -m pytest -q -p no:cacheprovider tests/test_smoke_train.py
	@echo "== 4/4 quality gate" && $(PY) -m triage.gate $(CANDIDATE) --tolerance $(TOLERANCE) --config $(CONFIG)

retrain:  ## data -> train -> check -> register -> promote to @production; stops at the first red step
	$(MAKE) data
	$(MAKE) train
	$(MAKE) check CANDIDATE=latest
	$(PY) -m triage.registry promote latest --config $(CONFIG)

production:  ## which model version is @production
	@$(PY) -m triage.registry status --config $(CONFIG)
