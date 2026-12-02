from __future__ import annotations

from ipaddress import IPv4Address
from typing import Annotated, Final

from pydantic import Field, TypeAdapter, validate_call
from typing_extensions import TypedDict

from pygismeteo_base import http, types
from pygismeteo_base.endpoints._base import EndpointABC
from pygismeteo_base.models import search_by_coordinates, search_by_ip, search_by_query


class SearchBase(EndpointABC[http.THttpClient]):
    __slots__ = ()

    _endpoint: Final = "search/cities"

    @classmethod
    @validate_call(config={"arbitrary_types_allowed": True})
    def _get_params_by_coordinates(
        cls, latitude: types.Latitude, longitude: types.Longitude, *, limit: types.SearchLimit
    ) -> tuple[str, dict[str, str]]:
        return cls._endpoint, {
            "latitude": str(latitude),
            "longitude": str(longitude),
            "limit": str(limit),
        }

    @classmethod
    @validate_call(config={"arbitrary_types_allowed": True})
    def _get_params_by_ip(cls, ip: IPv4Address, /) -> tuple[str, dict[str, str]]:
        return cls._endpoint, {"ip": str(ip)}

    @classmethod
    @validate_call(config={"arbitrary_types_allowed": True})
    def _get_params_by_query(cls, query: str, /) -> tuple[str, dict[str, str]]:
        return cls._endpoint, {"query": query}


class _ByCoordinatesResponse(TypedDict):
    response: search_by_coordinates.Model


response_by_coordinates: Final = TypeAdapter(_ByCoordinatesResponse)


class _ByIpResponse(TypedDict):
    response: search_by_ip.Model


response_by_ip: Final = TypeAdapter(_ByIpResponse)


class _ByQueryItems(TypedDict):
    items: Annotated[search_by_query.Model, Field(default=())]


class _ByQueryResponse(TypedDict):
    response: _ByQueryItems


response_by_query: Final = TypeAdapter(_ByQueryResponse)
