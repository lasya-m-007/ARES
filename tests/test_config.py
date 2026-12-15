import pytest

from ares.config import get_secret, load_settings


def test_settings_load():
    assert load_settings()["project"]["name"] == "ares"


def test_missing_secret_raises(monkeypatch):
    monkeypatch.delenv("NOT_A_REAL_KEY", raising=False)
    with pytest.raises(RuntimeError):
        get_secret("NOT_A_REAL_KEY")
