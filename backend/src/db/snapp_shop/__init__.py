

from typing import List
from models.snapp_market import SnappMarketPanel, SnappMarketProduct, SnappMarketProductUpdate
from db import create_unique_index, get_collection
from bson import ObjectId


# ---------------------------------------------------------------------------- #
#                               USER_SNAPP_MARKET                              #
# ---------------------------------------------------------------------------- #

# ---------------------------------- ERRORS ---------------------------------- #
SNAPP_MARKET_SELLER_EXISTS = Exception("این پنل اسنپ قبلا ثبت شده است")

# -------------------------------- COLLECTION -------------------------------- #
user_snapp_markets = get_collection("user_snapp_markets")
create_unique_index(user_snapp_markets, ["username"])


def get_user_snap_panels(user_id: ObjectId | str):
    user_id = str(user_id)
    return user_snapp_markets.find({
        "user_id": user_id
    })


def get_snap_panel(panel_id: ObjectId | str):
    panel_id = ObjectId(panel_id)
    return user_snapp_markets.find_one({
        "_id": panel_id
    })


def insert_new_panel(sm: SnappMarketPanel):
    query = {"username": sm.username}
    found = user_snapp_markets.find_one(query)
    if found:
        return SNAPP_MARKET_SELLER_EXISTS

    inserted = user_snapp_markets.insert_one(
        sm.model_dump()
    )
    return inserted.inserted_id


def delete_panel(panel_id: ObjectId | str):
    panel_id = ObjectId(panel_id)
    return user_snapp_markets.delete_one({
        "_id": panel_id
    })


# ---------------------------------------------------------------------------- #
#                             SNAPP_MARKET_PRODUCTS                            #
# ---------------------------------------------------------------------------- #
snapp_market_products = get_collection("snapp_market_products")
create_unique_index(user_snapp_markets, ["panel_id", "pid"])


def get_panel_products(panel_id: ObjectId | str, page_size:int, page_number:int):

    panel_id = str(panel_id)

    skip = (page_number - 1) * page_size

    return snapp_market_products.find({
        "panel_id": panel_id
    }).skip(skip).limit(page_size)


def insert_many_products(products: List[SnappMarketPanel]):

    return snapp_market_products.insert_many(
        [p.model_dump() for p in products]
    )


def update_product(panel_id: ObjectId | str, pid: str, update_data: SnappMarketProductUpdate) -> int:
    panel_id = str(panel_id)
    update_dict = update_data.model_dump(exclude_none=True)
    if not len(update_dict):
        return 0
    return snapp_market_products.update_one({
        "pid": pid, "panel_id": panel_id
    }, {
        '$set': update_dict
    }).modified_count
