import pandas as pd
import pytest

from imi import config
from imi.data import store


def _df(dates, hour=18):
    d = pd.to_datetime(dates)
    return pd.DataFrame({"date": d, "available_at": (d + pd.Timedelta(hours=hour)).tz_localize(config.TZ),
                         "x": range(len(d))})


def test_asof_join_never_looks_ahead():
    feat = _df(["2020-01-01", "2020-01-02", "2020-01-03"])
    dec = pd.DataFrame({"decision_time": pd.to_datetime(
        ["2020-01-02 09:15", "2020-01-02 17:59", "2020-01-02 18:00"]).tz_localize(config.TZ)})
    out = store.asof_join(dec, feat)
    assert out["x"].tolist() == [0, 0, 1]
    assert (out["available_at"] <= out["decision_time"]).all()


def test_save_rejects_lookahead_and_load_strips_holdout(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "CLEAN_DIR", tmp_path)
    monkeypatch.setattr(store, "registry", lambda: {"t": {}})
    bad = _df(["2020-01-02"], hour=-5)
    with pytest.raises(ValueError):
        store.save("t", bad)
    store.save("t", _df(["2022-12-30", "2023-01-02"]))
    assert len(store.load("t")) == 1
    with pytest.raises(PermissionError):
        store.load("t", holdout=True)
