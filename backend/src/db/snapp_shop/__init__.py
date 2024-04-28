

# from models.snapp_market import SnappMarket
# from db import create_unique_index, get_collection
# from bson import ObjectId

# user_markets = get_collection("user_snapp_markets")
# create_unique_index(user_online_shops, ["domain"])


# def get_user_shops(user_id: ObjectId | str):
#     user_id = str(user_id)
#     return user_online_shops.find({
#         "user_id": user_id
#     })


# def get_shop(shop_id: ObjectId | str):
#     shop_id = ObjectId(shop_id)
#     return user_online_shops.find_one({
#         "_id": shop_id
#     })


# def insert_new_shop(wc: WoocommerceShopModel):
#     query = {"domain": wc.domain}
#     found = user_online_shops.find_one(query)
#     if found:
#         return SHOP_DOMAIN_EXISTS

#     inserted = user_online_shops.insert_one(
#         wc.model_dump()
#     )
#     return inserted.inserted_id


# def validated_shop(shop_id: ObjectId | str):
#     shop_id = ObjectId(shop_id)
#     return user_online_shops.update_one({"_id": shop_id},
#                                         {
#                                             "$set": {"validated": 1}
#     })

# def invalidated_shop(shop_id: ObjectId | str):
#     shop_id = ObjectId(shop_id)
#     return user_online_shops.update_one({"_id": shop_id},
#                                         {
#                                             "$set": {"validated": -1}
#     })


# def delete_shop(shop_id: ObjectId | str):
#     shop_id = ObjectId(shop_id)
#     return user_online_shops.delete_one({
#         "_id": shop_id
#     })



# # def insert_new_torob_page(utp: UserTorobPage):

# #     query = {"torob_page_id": utp.torob_page_id}
# #     result = USER_TOROB_PAGES_COLLECTION.find_one(query)

# #     # ---------------------------------------------------------------------------- #
# #     #                                    ERRORS                                    #
# #     # ---------------------------------------------------------------------------- #
# #     if result:
# #         page = UserTorobPage(result)
# #         if page.user_id == utp.user_id:
# #             return errors.USER_TOROB_PAGE_DUPLICATE
# #         else:
# #             if page.verified:
# #                 return errors.VERIFIED_TOROB_PAGE_EXISTS
# #             else:
# #                 return errors.UNVERIFIED_TOROB_PAGE_EXISTS

# #     # ---------------------------------------------------------------------------- #
# #     #                                    INSERT                                    #
# #     # ---------------------------------------------------------------------------- #
# #     new_page = utp
# #     result = USER_TOROB_PAGES_COLLECTION.insert_one(new_page.model_dump())

# #     return None
