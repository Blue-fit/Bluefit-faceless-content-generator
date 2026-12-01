"""The monthly trend swipe file: what is breaking out for accounts like Blue Fit.

`backend/assets/trends/swipe.md` is written by hand once a month (the ig-viral pass:
reading 10-15 similar Instagram accounts in the user's own browser, ranking each
Reel by its views over that account's own median). It is committed, so a push
deploys it, and the weekly researcher reads it to borrow the SHAPE of what is
working (never the content). There is no Instagram API in this project by choice
(no Meta dependency), so this file is the only trend input.

Fail-soft: a missing or empty file means the researcher runs exactly as before.
"""

from __future__ import annotations

import functools
from pathlib import Path

import structlog

logger = structlog.get_logger(__name__)

_FILE = Path(__file__).resolve().parents[2] / "assets" / "trends" / "swipe.md"
_MAX_CHARS = 12_000  # keep the researcher's message bounded if the file grows


@functools.cache
def load_swipe() -> str:
    """The swipe file's text, or "" when there is none yet."""
    try:
        text = _FILE.read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        logger.warning("trends.swipe_missing", path=str(_FILE))
        return ""
    if len(text) > _MAX_CHARS:
        logger.warning("trends.swipe_truncated", chars=len(text))
        text = text[:_MAX_CHARS]
    return text
