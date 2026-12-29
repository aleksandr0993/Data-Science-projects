"""Общая загрузка учебных датасетов Яндекс.Практикума для ноутбуков портфолио."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd

S3_BASE = "https://code.s3.yandex.net/datasets/"
ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "datasets"


def load_dataset(name: str, **read_csv_kwargs: Any) -> pd.DataFrame:
    """Читает CSV из ``datasets/<name>`` рядом с этим модулем, иначе с ``code.s3.yandex.net``."""
    local = DATA_DIR / name
    source = local if local.exists() else S3_BASE + name
    return pd.read_csv(source, **read_csv_kwargs)