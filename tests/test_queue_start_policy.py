"""Tests for queue park-until-start (no auto-start)."""

from __future__ import annotations

import src.db as db_mod
from src.research_queue import ResearchQueueStore


def _fresh_store(tmp_path, monkeypatch):
    db_path = tmp_path / "queue_test.db"
    monkeypatch.setattr(db_mod, "DB_PATH", db_path)
    return ResearchQueueStore()


def test_add_is_parked_until_start(tmp_path, monkeypatch):
    store = _fresh_store(tmp_path, monkeypatch)
    result = store.add_tickers(
        "HOLDT1",
        template="all",
        skip_existing=False,
        start_policy="prompt_now",
        confirm_seconds=60,
    )
    assert len(result["created"]) == 1
    item = result["created"][0]
    assert item.deferred is True
    assert item.hold_until is None
    assert item.start_policy == "overnight"
    assert store.claim_next() is None


def test_overnight_deferred_until_start(tmp_path, monkeypatch):
    store = _fresh_store(tmp_path, monkeypatch)
    result = store.add_tickers(
        "OVNT1",
        template="memo",
        skip_existing=False,
        start_policy="overnight",
    )
    item = result["created"][0]
    assert item.deferred is True
    assert store.claim_next() is None
    assert store.start_overnight() >= 1
    claimed = store.claim_next()
    assert claimed is not None
    assert claimed.ticker == "OVNT1"


def test_defer_and_remove(tmp_path, monkeypatch):
    store = _fresh_store(tmp_path, monkeypatch)
    result = store.add_tickers(
        "DEFR1",
        skip_existing=False,
        start_policy="overnight",
    )
    item = result["created"][0]
    assert item.deferred is True
    assert store.claim_next() is None
    assert store.remove_ticker("DEFR1") >= 1
