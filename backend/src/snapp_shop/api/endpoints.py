from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query
from models.snapp_market import SnappMarketPanel, SnappMarketProduct, SnappMarketProductUpdate
import db.snapp_shop as db_snap

snapp_market_routes = APIRouter(prefix="/snappmarket", tags=["Catalogue"])


def getUser():
    # The demo represents a single operator. This is not authentication.
    return "demo"


def owned_panel(panel_id: str = Query(), user_id: str = Depends(getUser)):
    if not db_snap.get_snap_panel(panel_id, user_id):
        raise HTTPException(status_code=404, detail="Panel not found")
    return panel_id


@snapp_market_routes.get("/panels")
def getPanels(user_id: str = Depends(getUser)) -> List[SnappMarketPanel]:
    return list(db_snap.get_user_snap_panels(user_id))


@snapp_market_routes.get('/products')
def get_panel_products(
        panel_id: str = Depends(owned_panel),
        page_size: int = Query(20, ge=1, le=100),
        page_number: int = Query(1, ge=1)) -> List[SnappMarketProduct]:
    return list(db_snap.get_panel_products(panel_id, page_size, page_number))


@snapp_market_routes.patch('/product')
def update_product(
        update_data: SnappMarketProductUpdate,
        panel_id: str = Depends(owned_panel),
        pid: str = Query(...)):
    try:
        modified = db_snap.update_product(panel_id, pid, update_data)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    if modified is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"modified": int(modified), "message": "successful"}
