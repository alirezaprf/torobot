from typing import List
from models.snapp_market import SnappMarketProduct, SnappMarketProductUpdate
from db import create_unique_index, get_collection


user_snapp_markets = get_collection("user_snapp_markets")
snapp_market_products = get_collection("snapp_market_products")


def ensure_indexes():
    create_unique_index(user_snapp_markets, ["username"])
    create_unique_index(snapp_market_products, ["panel_id", "pid"])


def get_user_snap_panels(user_id: str):
    return user_snapp_markets.find({"user_id": user_id})


def get_snap_panel(panel_id: str, user_id: str):
    return user_snapp_markets.find_one({"_id": panel_id, "user_id": user_id})


def get_panel_products(panel_id: str, page_size: int, page_number: int):
    skip = (page_number - 1) * page_size
    return snapp_market_products.find({
        "panel_id": panel_id
    }).sort("pid", 1).skip(skip).limit(page_size)


def insert_many_products(products: List[SnappMarketProduct]):
    # Starting the demo again must preserve the operator's edits.
    for p in products:
        snapp_market_products.update_one(
            {"panel_id": p.panel_id, "pid": p.pid},
            {"$setOnInsert": p.model_dump()}, upsert=True
        )


def update_product(panel_id: str, pid: str, update_data: SnappMarketProductUpdate):
    update_dict = update_data.model_dump(exclude_none=True)
    query = {"pid": pid, "panel_id": panel_id}
    # Check the other bound in the write itself, even with concurrent editors.
    if len(update_dict) == 2:
        if update_data.min_price > update_data.max_price:
            raise ValueError("Minimum exceeds maximum")
    elif "min_price" in update_dict:
        query["max_price"] = {"$gte": update_data.min_price}
    else:
        query["min_price"] = {"$lte": update_data.max_price}

    result = snapp_market_products.update_one(query, {"$set": update_dict})
    if result.matched_count:
        return result.modified_count
    if snapp_market_products.find_one({"pid": pid, "panel_id": panel_id}, {"_id": 1}):
        raise ValueError("Minimum exceeds maximum")
    return None
