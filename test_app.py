from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_summary_works():
    r = client.get("/kpi")
    assert r.status_code == 200
    assert r.json()["total_orders"] > 0

def test_product_chart_works():
    r = client.get("/charts/product")
    assert r.status_code == 200
    assert len(r.json()["labels"]) > 0