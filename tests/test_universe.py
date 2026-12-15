from ares.config import ROOT, load_settings


def test_universe_has_ten_unique_tickers():
    groups = load_settings(ROOT / "config" / "universe.toml")
    tickers = [t for group in groups.values() for t in group]
    assert len(tickers) == len(set(tickers)) == 10
