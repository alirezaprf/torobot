from fastapi import (APIRouter, Depends, status,
                     HTTPException, Query, BackgroundTasks)

from models.user import UserModel
from users.api.auth import getUser
from bson import ObjectId
from utils.api_utils import SUCCESS_DICT


snapp_market_routes = APIRouter(prefix="/snappmarket", tags=["🐍 Snapp Market🐍 "]
                                )


@snapp_market_routes.get("/markets")
def getMarkets(user: UserModel = Depends(getUser)):
    pass


@snapp_market_routes.post("/market")
def createMarkets(user: UserModel = Depends(getUser)):
    pass


@snapp_market_routes.delete("/market")
def deleteMarkets(id: str = Query(description="Object id of shop"), user: UserModel = Depends(getUser)):
    # try:
    #     id = ObjectId(id)
    # except:
    #     raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
    #                         detail="bad ObjectId")

    # result = db_wc_shop.delete_shop(id)
    # if result:
    #     return {
    #         **SUCCESS_DICT,
    #         "deleted_count" : result.deleted_count
    #     }

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
