"""Notify laptop when tickers are parked on the research queue."""

from __future__ import annotations

import logging
import os
from typing import Iterable

from src.ntfy import resolve_public_base_url, send_ntfy
from src.research_queue import QueueItem

logger = logging.getLogger(__name__)


def notify_parked(items: Iterable[QueueItem]) -> None:
    items = list(items)
    if not items:
        return
    if os.getenv("QUEUE_NTFY_ENABLED", "1").strip().lower() in {"0", "false", "no", "off"}:
        return

    base = resolve_public_base_url()
    tickers = ", ".join(i.ticker for i in items[:8])
    extra = f" (+{len(items) - 8} more)" if len(items) > 8 else ""
    send_ntfy(
        title="Equity queue — parked (not started)",
        message=(
            f"{tickers}{extra} added to the research queue. "
            f"Nothing will run until you open the queue and click Start overnight."
        ),
        priority=3,
        tags="inbox_tray,chart_with_upwards_trend",
        click=f"{base}/queue",
    )
    logger.info("Queue parked ntfy sent for %s", tickers)
