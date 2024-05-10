from typing import Union, Optional
from pydantic import BaseModel, Field
from .base import MyBaseModel
from pydantic_mongo import ObjectIdField


class SnappMarketPanel(MyBaseModel):
    id: Optional[ObjectIdField] = Field(alias="_id", default=None)
    username: str
    password: str
    user_id: ObjectIdField
    #TODO -  add panel info here
class SnappMarketPanelCreate(MyBaseModel):
    username: str
    password: str



class SnappMarketProduct(MyBaseModel):
    id: Optional[ObjectIdField] = Field(alias="_id", default=None)
    product_data: dict
    user_id: ObjectIdField
    panel_id: ObjectIdField
    pid : str
    min_price : Optional[float] = None
    max_price : Optional[float] = None

class SnappMarketProductUpdate(MyBaseModel):
    min_price : float = None
    max_price : float = None


