from __future__ import annotations

import logging
import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / ".env"


def _load_env_file(path: Path = ENV_PATH) -> None:
    if not path.exists():
        return

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


_load_env_file()

DATA_DIR = Path(os.getenv("ANIPLUS_DATA_DIR", "D:/data")).expanduser()
ORIGIN_CODES = [int(code.strip()) for code in os.getenv("ANIPLUS_ORIGIN_CODES", "437,436,407").split(",") if code.strip()]
RESERVE_OUTPUT_PREFIX = os.getenv("ANIPLUS_RESERVE_OUTPUT_PREFIX", "goods_reserve")
ORIGIN_OUTPUT_PREFIX = os.getenv("ANIPLUS_ORIGIN_OUTPUT_PREFIX", "goods_origin")


def configure_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
    )


def validate_settings() -> None:
    if not ORIGIN_CODES:
        raise ValueError("ANIPLUS_ORIGIN_CODES is empty.")
