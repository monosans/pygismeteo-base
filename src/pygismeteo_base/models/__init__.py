"""Pydantic-модели ответов Gismeteo API, неизменяемые и хешируемые."""

from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pygismeteo_base.models import (
        current,
        enums,
        search_by_coordinates,
        search_by_ip,
        search_by_query,
        step3,
        step6,
        step24,
    )
else:
    # Модуль с моделями загружается при первом обращении к нему: клиенту,
    # которому нужна только текущая погода, не нужны модели прогнозов.
    def __getattr__(name: str) -> object:
        if name in __all__:
            return importlib.import_module(f"{__name__}.{name}")
        msg = f"module {__name__!r} has no attribute {name!r}"
        raise AttributeError(msg)

    def __dir__() -> list[str]:
        return list({*globals(), *__all__})


__all__ = (
    "current",
    "enums",
    "search_by_coordinates",
    "search_by_ip",
    "search_by_query",
    "step3",
    "step6",
    "step24",
)
