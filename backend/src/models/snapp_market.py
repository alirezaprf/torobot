from typing import Optional
from pydantic import Field, ConfigDict, model_validator
from .base import MyBaseModel


class SnappMarketPanel(MyBaseModel):
    id: str = Field(alias="_id")
    username: str
    user_id: str


class SnappMarketProduct(MyBaseModel):
    product_data: dict
    user_id: str
    panel_id: str
    pid: str
    min_price: Optional[int] = None
    max_price: Optional[int] = None


class SnappMarketProductUpdate(MyBaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    min_price: Optional[int] = Field(None, ge=0, le=999_999_999)
    max_price: Optional[int] = Field(None, ge=0, le=999_999_999)

    @model_validator(mode="after")
    def check_fields(self):
        if not self.model_fields_set or any(
            getattr(self, field) is None for field in self.model_fields_set
        ):
            raise ValueError("Supply at least one price in whole tomans")
        return self
