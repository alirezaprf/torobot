import mongomock
import pytest
from fastapi.testclient import TestClient
from pymongo.errors import DuplicateKeyError
import db.snapp_shop as db
from demo import seed
from main import app
from snapp_shop.api.endpoints import getUser

ROOT = "/api/v1/snappmarket"
PRODUCT = ROOT + "/product?panel_id=studio&pid=1001"
LIST = ROOT + "/products?panel_id=studio"


@pytest.fixture
def api(monkeypatch):
    mongo = mongomock.MongoClient().test
    monkeypatch.setattr(db, "user_snapp_markets", mongo.panels)
    monkeypatch.setattr(db, "snapp_market_products", mongo.products)
    with TestClient(app) as client:
        yield client
    app.dependency_overrides.clear()


def test_seed_preserves_edits(api):
    assert api.get(ROOT + "/panels").json()[0]["_id"] == "studio"
    assert api.patch(PRODUCT, json={"min_price": 123}).json()["modified"] == 1
    assert api.patch(PRODUCT, json={"min_price": 123}).json()["modified"] == 0
    seed()
    rows = api.get(LIST).json()
    assert len(rows) == 12 and rows[0]["min_price"] == 123
    with pytest.raises(DuplicateKeyError):
        db.snapp_market_products.insert_one({"panel_id": "studio", "pid": "1001"})


def test_pagination(api):
    first = api.get(LIST + "&page_size=6").json()
    second = api.get(LIST + "&page_size=6&page_number=2").json()
    assert len(first) == len(second) == 6
    assert first + second == api.get(LIST).json()
    assert api.get(LIST + "&page_number=0").status_code == 422


@pytest.mark.parametrize("data", [
    {}, {"min_price": None}, {"max_price": -1}, {"max_price": 1.2},
    {"min_price": "100"}, {"min_price": True}, {"pid": "new"},
    {"min_price": 3000000}, {"max_price": 1}, {"min_price": 2, "max_price": 1}
])
def test_bad_edit_preserves_row(api, data):
    before = api.get(LIST).json()[0]
    assert api.patch(PRODUCT, json=data).status_code == 422
    assert api.get(LIST).json()[0] == before


def test_update_both_bounds(api):
    assert api.patch(PRODUCT, json={"min_price": 5, "max_price": 5}).status_code == 200
    assert api.patch(PRODUCT, json={"min_price": 6}).status_code == 422
    assert api.patch(PRODUCT + "9", json={"min_price": 1}).status_code == 404


def test_other_operator(api):
    app.dependency_overrides[getUser] = lambda: "another-user"
    assert api.get(ROOT + "/panels").json() == []
    assert api.get(LIST).status_code == 404
    assert api.patch(PRODUCT, json={"min_price": 1}).status_code == 404
