"""Entrypoint: `python -m intelliprompt`."""

from __future__ import annotations

from intelliprompt.log_setup import configure_logging
from intelliprompt.paths import ensure_app_dirs
from intelliprompt.ui import run_app


def main() -> None:
    ensure_app_dirs()
    configure_logging()
    run_app()


if __name__ == "__main__":
    main()
