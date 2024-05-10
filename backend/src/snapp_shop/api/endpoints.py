from typing import List
from fastapi import (APIRouter, Depends, status,
                     HTTPException, Query, BackgroundTasks)

from models.snapp_market import SnappMarketPanel, SnappMarketPanelCreate, SnappMarketProduct, SnappMarketProductUpdate
from models.user import UserModel
from users.api.auth import getUser
from bson import ObjectId
from utils.api.api_utils import SUCCESS_DICT
import db.snapp_shop as db_snap
from snapp_shop.core.snapp_api import SnappApiV1


snapp_market_routes = APIRouter(prefix="/snappmarket", tags=["🐍 Snapp Market🐍 "]
                                )


@snapp_market_routes.get("/panels")
def getPanels(user: UserModel = Depends(getUser)) -> List[SnappMarketPanel]:
    # TODO -  add response type
    return db_snap.get_user_snap_panels(user.id)


@snapp_market_routes.get("/panel")
def getPanel(panel_id: str = Query(description="Object id of panel"),  user: UserModel = Depends(getUser)):
    # TODO -  add response type
    return db_snap.get_snap_panel(panel_id)


@snapp_market_routes.post("/panel")
def createPanel(sm: SnappMarketPanelCreate,
                bt: BackgroundTasks,
                user: UserModel = Depends(getUser)):

    inserted_id = db_snap.insert_new_panel(
        SnappMarketPanel(
            user_id=user.id,
            **sm.model_dump()
        )
    )
    if inserted_id == db_snap.SNAPP_MARKET_SELLER_EXISTS:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                            detail=str(db_snap.SNAPP_MARKET_SELLER_EXISTS))

    bt.add_task(
        extract_panel_products, inserted_id
    )

    return {
        "message": "successful",
        "panel_id": str(inserted_id)
    }


@snapp_market_routes.delete("/panel")
def deletePanel(panel_id: str = Query(description="Object id of snapp panel"), user: UserModel = Depends(getUser)):
    try:
        panel_id = ObjectId(panel_id)
    except:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="bad ObjectId")

    result = db_snap.delete_panel(panel_id)
    if result and result.deleted_count:
        return {
            **SUCCESS_DICT,
            "deleted_count": result.deleted_count
        }

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)


@snapp_market_routes.get('/products')
def get_panel_products(
        panel_id: str = Query(description="Object id of snapp panel"),
        page_size: int = Query(20), page_number: int = Query(1),
        user: UserModel = Depends(getUser)) -> List[SnappMarketProduct]:
    return db_snap.get_panel_products(panel_id, page_size, page_number)


@snapp_market_routes.patch('/product')
def update_product(
        update_data: SnappMarketProductUpdate,
        panel_id: str = Query(description="Object id of snapp panel"),
        pid: str = Query(...),
        user: UserModel = Depends(getUser)):
    modified = db_snap.update_product(panel_id, pid, update_data)
    return {
        "modified": int(modified),
        **SUCCESS_DICT
    }


# ---------------------------------------------------------------------------- #
#                              🔙🤔BACKGROUND🔙🤔                              #
# ---------------------------------------------------------------------------- #

def extract_panel_products(panel_id: ObjectId):
    panel = db_snap.get_snap_panel(panel_id)
    if panel:
        panel = SnappMarketPanel(**panel)
    else:
        return

    sapi = SnappApiV1(panel.username, panel.password)
    raw_products = sapi.get_all_products()

    products: List[SnappMarketProduct] = []
    for p in raw_products:
        sp = SnappMarketProduct(user_id=panel.user_id, panel_id=panel.id, product_data=p, pid=p['id'])
        products.append(sp)

    db_snap.insert_many_products(products)
    print(f"Snapp produts ({len(products)}) of {panel.username} inserted")
