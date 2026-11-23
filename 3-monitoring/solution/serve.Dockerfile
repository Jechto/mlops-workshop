# The prediction service as a container: the environment from uv.lock, the code, one command.
#   docker build -f serve.Dockerfile -t eurosat-triage-api .     (make serve does this for you)
FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:0.12 /uv /bin/uv

# The environment lives outside /app, so bind-mounting the code over /app (compose.yaml) keeps it.
ENV UV_PROJECT_ENVIRONMENT=/opt/venv UV_LINK_MODE=copy UV_COMPILE_BYTECODE=1 PATH=/opt/venv/bin:$PATH
WORKDIR /app
COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --locked --no-dev --no-install-project --no-cache

COPY configs/ configs/
COPY pipeline/ pipeline/
COPY triage/ triage/

# MLflow unpacks the model to a temporary directory; the container runs as the participant's user.
ENV HOME=/tmp MLFLOW_DISABLE_TELEMETRY=true DO_NOT_TRACK=true
EXPOSE 8000
CMD ["uvicorn", "triage.serve:app", "--host", "127.0.0.1", "--port", "8000"]
