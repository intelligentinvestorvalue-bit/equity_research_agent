"""Cooperative cancellation for in-flight research jobs (free Ollama / Gemini)."""

from __future__ import annotations

import threading
from contextvars import ContextVar, Token
from typing import Any


class JobCancelled(Exception):
    """Raised when a research job is cancelled by the user."""

    def __init__(self, job_id: str = "", message: str = "Job cancelled by user") -> None:
        self.job_id = job_id
        super().__init__(message)


_lock = threading.RLock()
_events: dict[str, threading.Event] = {}
_clients: dict[str, Any] = {}  # active httpx clients to close on cancel
_current_job_id: ContextVar[str | None] = ContextVar("cancel_job_id", default=None)


def bind_job(job_id: str) -> Token:
    """Register cancel event and bind this worker thread's ContextVar."""
    with _lock:
        ev = _events.get(job_id)
        if ev is None:
            ev = threading.Event()
            _events[job_id] = ev
    return _current_job_id.set(job_id)


def unbind_job(token: Token, job_id: str | None = None) -> None:
    _current_job_id.reset(token)
    if job_id:
        clear(job_id)


def current_job_id() -> str | None:
    return _current_job_id.get()


def request_cancel(job_id: str) -> bool:
    """Signal cancel and close any in-flight HTTP client for this job."""
    with _lock:
        ev = _events.get(job_id)
        if ev is None:
            ev = threading.Event()
            _events[job_id] = ev
        already = ev.is_set()
        ev.set()
        client = _clients.pop(job_id, None)
    if client is not None:
        try:
            client.close()
        except Exception:  # noqa: BLE001
            pass
    return not already  # True if this call was the first cancel signal


def is_cancelled(job_id: str | None = None) -> bool:
    jid = job_id or _current_job_id.get()
    if not jid:
        return False
    with _lock:
        ev = _events.get(jid)
        return bool(ev and ev.is_set())


def check_cancelled(job_id: str | None = None) -> None:
    jid = job_id or _current_job_id.get()
    if jid and is_cancelled(jid):
        raise JobCancelled(jid)


def register_http_client(client: Any, job_id: str | None = None) -> None:
    jid = job_id or _current_job_id.get()
    if not jid:
        return
    with _lock:
        _clients[jid] = client
        if _events.get(jid) and _events[jid].is_set():
            try:
                client.close()
            except Exception:  # noqa: BLE001
                pass


def unregister_http_client(client: Any, job_id: str | None = None) -> None:
    jid = job_id or _current_job_id.get()
    if not jid:
        return
    with _lock:
        cur = _clients.get(jid)
        if cur is client:
            _clients.pop(jid, None)


def clear(job_id: str) -> None:
    with _lock:
        _events.pop(job_id, None)
        client = _clients.pop(job_id, None)
    if client is not None:
        try:
            client.close()
        except Exception:  # noqa: BLE001
            pass


CANCELLABLE_STATUSES = frozenset(
    {"queued", "planning", "awaiting_approval", "running"}
)
