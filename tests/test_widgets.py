"""Test suite for the Widget Store API.

The first four tests pass against the starter code. The rest are RED until the
candidate fixes the stock filter and implements PATCH (see PROBLEM.md).
"""

import pytest
from fastapi.testclient import TestClient

from app import db
from app.main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def _reset_store():
    db.reset()


# --- Already passing -------------------------------------------------------
def test_list_all():
    r = client.get("/widgets")
    assert r.status_code == 200
    assert len(r.json()) == 3


def test_get_one():
    r = client.get("/widgets/1")
    assert r.status_code == 200
    assert r.json()["name"] == "Gizmo"


def test_get_missing():
    assert client.get("/widgets/999").status_code == 404


def test_create():
    r = client.post("/widgets", json={"name": "Bolt", "price": 1.25})
    assert r.status_code == 201
    assert r.json()["id"] == 4


# --- RED until the work is done -------------------------------------------
def test_in_stock_filter_true():
    r = client.get("/widgets?in_stock=true")
    assert r.status_code == 200
    names = {w["name"] for w in r.json()}
    assert names == {"Gizmo", "Cog"}  # Sprocket is out of stock


def test_in_stock_filter_false():
    r = client.get("/widgets?in_stock=false")
    assert r.status_code == 200
    names = {w["name"] for w in r.json()}
    assert names == {"Sprocket"}


def test_patch_partial_update():
    r = client.patch("/widgets/2", json={"in_stock": True})
    assert r.status_code == 200
    body = r.json()
    assert body["in_stock"] is True
    assert body["name"] == "Sprocket"  # untouched fields stay the same
    assert body["price"] == 4.50


def test_patch_rejects_negative_price():
    assert client.patch("/widgets/1", json={"price": -5}).status_code == 422


def test_patch_rejects_unknown_field():
    assert client.patch("/widgets/1", json={"color": "red"}).status_code == 422


def test_patch_missing_widget():
    assert client.patch("/widgets/999", json={"price": 5}).status_code == 404
