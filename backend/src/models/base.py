from datetime import datetime as dt, UTC
from pydantic import BaseModel
from bson import ObjectId
from typing import Any
import pydantic


# class BaseOrmModel(BaseModel):
#     """Model with created_at & updated_at.
#     """
#     id: ObjectId
#     created_at: dt = None
#     updated_at: dt = None

#     def model_dump(self, *, mode: str = 'python', include: set[int] | set[str] | dict[int, Any] | dict[str, Any] | None = None, exclude: set[int] | set[str] | dict[int, Any] | dict[str, Any] | None = None, by_alias: bool = False, exclude_unset: bool = False, exclude_defaults: bool = False, exclude_none: bool = False, round_trip: bool = False, warnings: bool = True) -> dict[str, Any]:
#         if not self.created_at:
#             self.created_at = dt.now(UTC)
#         self.updated_at = dt.now(UTC)

#         result = super().model_dump(mode=mode, include=include, exclude=exclude, by_alias=by_alias, exclude_unset=exclude_unset,
#                                     exclude_defaults=exclude_defaults, exclude_none=exclude_none, round_trip=round_trip, warnings=warnings)

#         result['_id'] = result.pop('id')

class MyBaseModel(BaseModel):
    class Config:
        arbitrary_types_allowed = True