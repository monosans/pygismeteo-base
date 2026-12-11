from __future__ import annotations

from typing import Final

from pydantic import TypeAdapter, validate_call
from typing_extensions import TypedDict

from pygismeteo_base import http, types
from pygismeteo_base.endpoints._base import EndpointABC
from pygismeteo_base.models import current


class CurrentBase(EndpointABC[http.THttpClient]):
    __slots__ = ()

    _endpoint: Final = "weather/current"

    @classmethod
    @validate_call(config={"arbitrary_types_allowed": True})
    def _get_params_by_coordinates(
        cls, latitude: types.Latitude, longitude: types.Longitude
    ) -> tuple[str, dict[str, str]]:
        return cls._endpoint, {"latitude": str(latitude), "longitude": str(longitude)}

    @classmethod
    @validate_call(config={"arbitrary_types_allowed": True})
    def _get_params_by_id(cls, id_: types.LocalityID, /) -> tuple[str, dict[str, str]]:
        return f"{cls._endpoint}/{id_}", {}


class _Response(TypedDict):
    response: current.Model


response: Final = TypeAdapter(_Response)
