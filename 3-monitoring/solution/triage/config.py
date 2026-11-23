"""Training configuration: a YAML file loaded into dataclasses, plus `section.key=value` overrides."""

from dataclasses import asdict, dataclass, field, fields, is_dataclass

import yaml


@dataclass
class ModelConfig:
    width: int = 32
    dropout: float = 0.0


@dataclass
class TrainConfig:
    epochs: int = 5
    batch_size: int = 128
    lr: float = 0.002
    weight_decay: float = 0.0


@dataclass
class MlflowConfig:
    tracking_uri: str = "http://localhost:5000"
    experiment: str = "eurosat-triage"
    registered_model: str = "eurosat-triage"


@dataclass
class Config:
    seed: int = 42
    threads: int = 4
    model: ModelConfig = field(default_factory=ModelConfig)
    train: TrainConfig = field(default_factory=TrainConfig)
    mlflow: MlflowConfig = field(default_factory=MlflowConfig)


def _build(cls, values):
    known = {f.name: f for f in fields(cls)}
    unknown = set(values) - set(known)
    if unknown:
        raise ValueError(f"unknown config keys for {cls.__name__}: {sorted(unknown)}")
    kwargs = {}
    for name, value in values.items():
        ftype = known[name].type
        kwargs[name] = _build(ftype, value) if is_dataclass(ftype) else ftype(value)
    return cls(**kwargs)


def load_config(path="configs/train.yaml", overrides=()):
    """Load YAML into a Config. Overrides look like `train.lr=0.01` and win over the file."""
    with open(path) as f:
        values = yaml.safe_load(f) or {}
    for item in overrides:
        key, _, raw = item.partition("=")
        *sections, leaf = key.split(".")
        target = values
        for s in sections:
            target = target.setdefault(s, {})
        target[leaf] = yaml.safe_load(raw)
    return _build(Config, values)


def flatten(cfg):
    """{'train.lr': 0.002, ...}: handy for logging params."""
    out = {}

    def walk(prefix, d):
        for k, v in d.items():
            if isinstance(v, dict):
                walk(f"{prefix}{k}.", v)
            else:
                out[f"{prefix}{k}"] = v

    walk("", asdict(cfg))
    return out
