"""Persistent API usage counters."""

from __future__ import annotations

import json
import threading
from dataclasses import dataclass
from pathlib import Path


@dataclass
class ApiUsage:
    total_calls: int = 0
    successful_calls: int = 0
    failed_calls: int = 0

    def to_json(self) -> dict[str, int]:
        return {
            "total_calls": self.total_calls,
            "successful_calls": self.successful_calls,
            "failed_calls": self.failed_calls,
        }


class ApiUsageStore:
    def __init__(self, path: Path):
        self._path = path
        self._lock = threading.Lock()
        self._usage = self._load()

    def _load(self) -> ApiUsage:
        if not self._path.is_file():
            return ApiUsage()
        try:
            data = json.loads(self._path.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                return ApiUsage()
            return ApiUsage(
                total_calls=int(data.get("total_calls", 0)),
                successful_calls=int(data.get("successful_calls", 0)),
                failed_calls=int(data.get("failed_calls", 0)),
            )
        except (OSError, ValueError, json.JSONDecodeError):
            return ApiUsage()

    def _save(self) -> None:
        self._path.parent.mkdir(parents=True, exist_ok=True)
        self._path.write_text(
            json.dumps(self._usage.to_json(), indent=2),
            encoding="utf-8",
        )

    def snapshot(self) -> ApiUsage:
        with self._lock:
            return ApiUsage(
                total_calls=self._usage.total_calls,
                successful_calls=self._usage.successful_calls,
                failed_calls=self._usage.failed_calls,
            )

    def record_call(self, success: bool) -> ApiUsage:
        with self._lock:
            self._usage.total_calls += 1
            if success:
                self._usage.successful_calls += 1
            else:
                self._usage.failed_calls += 1
            self._save()
            return ApiUsage(
                total_calls=self._usage.total_calls,
                successful_calls=self._usage.successful_calls,
                failed_calls=self._usage.failed_calls,
            )
