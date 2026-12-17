from models.snapp_market import SnappMarketProduct
import db.snapp_shop as db_snap

# Fictional inventory. Amounts are whole tomans.
CATALOGUE = [
    ("audio", "Echo wireless headphones", "هدفون بی‌سیم اکو", 2450000, 2890000),
    ("camera", "Vista instant camera", "دوربین چاپ سریع ویستا", 4200000, 4850000),
    ("watch", "Orbit sports watch", "ساعت ورزشی اوربیت", 1880000, 2100000),
    ("keyboard", "Tactile mini keyboard", "کیبورد کوچک تاکتایل", 1300000, 1560000),
    ("speaker", "Dune pocket speaker", "اسپیکر جیبی دون", 950000, 1120000),
    ("mouse", "Glide wireless mouse", "ماوس بی‌سیم گلاید", 710000, 835000),
    ("monitor", "Frame 24-inch display", "مانیتور ۲۴ اینچی فریم", 8400000, 9210000),
    ("mic", "Studio USB microphone", "میکروفون استودیو", 1640000, 1900000),
    ("audio", "Wave studio headphones", "هدفون استودیو ویو", 1950000, 2240000),
    ("camera", "Field action camera", "دوربین ورزشی فیلد", 5100000, 5450000),
    ("watch", "Tempo fitness tracker", "دستبند هوشمند تمپو", 850000, 975000),
    ("keyboard", "Slate desktop keyboard", "کیبورد رومیزی اسلیت", 970000, 1250000),
]


def seed():
    db_snap.ensure_indexes()
    db_snap.user_snapp_markets.update_one(
        {"_id": "studio"}, {"$setOnInsert": {"username": "Studio", "user_id": "demo"}},
        upsert=True,
    )
    products = []
    for i, (icon, title, fa, low, high) in enumerate(CATALOGUE, 1):
        products.append(SnappMarketProduct(
            panel_id="studio", user_id="demo", pid=str(1000+i),
            product_data={"title": title, "title_fa": fa, "thumbnail": icon,
                          "product_number": f"{icon[:3].upper()}-{200+i}"},
            min_price=low, max_price=high,
        ))
    db_snap.insert_many_products(products)
