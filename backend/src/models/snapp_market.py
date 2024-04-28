from pydantic import BaseModel



class SnappMarket(BaseModel):
    price : float
    name : str