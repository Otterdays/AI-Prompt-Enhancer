"""Rotate file logs under the app data logs directory."""

from __future__ import annotations

import logging
from logging.handlers import RotatingFileHandler

from intelliprompt.paths import logs_dir


LOG_NAME = "intelliprompt.log"
MAX_BYTES = 512_000
BACKUP_COUNT = 4


def configure_logging(level: int = logging.INFO) -> None:
    log_path = logs_dir() / LOG_NAME
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    handler = RotatingFileHandler(
        log_path,
        maxBytes=MAX_BYTES,
        backupCount=BACKUP_COUNT,
        encoding="utf-8",
    )
    handler.setFormatter(formatter)
    root = logging.getLogger()
    root.setLevel(level)
    if not any(isinstance(h, RotatingFileHandler) for h in root.handlers):
        root.addHandler(handler)
