import os
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def load_settings(path=ROOT / "config" / "settings.toml"):
    with open(path, "rb") as f:
        return tomllib.load(f)


def get_secret(name):
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(f"Missing secret: {name}. Add it to .env")
    return value
