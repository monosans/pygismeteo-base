"""Адаптеры ответов для pygismeteo до 8.0.9 и aiopygismeteo до 7.0.10 включительно.

Новые версии клиентов берут адаптер из модуля своего эндпоинта и не загружают
модели остальных эндпоинтов. Модуль можно удалить в pygismeteo-base 7.
"""

from __future__ import annotations

from pygismeteo_base.endpoints.current import response as current
from pygismeteo_base.endpoints.search import (
    response_by_coordinates as search_by_coordinates,
    response_by_ip as search_by_ip,
    response_by_query as search_by_query,
)
from pygismeteo_base.endpoints.step3 import response as step3
from pygismeteo_base.endpoints.step6 import response as step6
from pygismeteo_base.endpoints.step24 import response as step24

__all__ = (
    "current",
    "search_by_coordinates",
    "search_by_ip",
    "search_by_query",
    "step3",
    "step6",
    "step24",
)
