"""Общая загрузка учебных датасетов Яндекс.Практикума для ноутбуков портфолио."""

from __future__ import annotations

import os
from typing import Any

import pandas as pd

S3_BASE = "https://code.s3.yandex.net/datasets/"


def load_dataset(name: str, **read_csv_kwargs: Any) -> pd.DataFrame:
    """Читает CSV из ``datasets/<name>``, при отсутствии — с ``code.s3.yandex.net``."""
    local = os.path.join("datasets", name)
    source = local if os.path.exists(local) else S3_BASE + name
    return pd.read_csv(source, **read_csv_kwargs)