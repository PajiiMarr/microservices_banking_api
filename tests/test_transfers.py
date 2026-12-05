from fastapi.testclient import TestClient
from app.main import app
from app.database import SessionLocal
from app import models

client = TestClient(app)

def setup_module():
    db = SessionLocal()
    a = db.get(models.Account, 1)
    b = db.get(models.Account, 2)
    if a: a.balance = 50000.0
    if b: b.balance = 500.0
    db.commit(); db.close()

def test_transfer_success():
    r = client.post("/transfer", json={"from_account": 1, "to_account": 2, "amount": 100})
    assert r.status_code == 200
    assert r.json()["status"] == "completed"

def test_transfer_fraud_flag():
    r = client.post("/transfer", json={"from_account": 1, "to_account": 2, "amount": 20000})
    assert r.status_code == 200
    assert r.json()["flagged"] is True

def test_transfer_insufficient():
    r = client.post("/transfer", json={"from_account": 1, "to_account": 2, "amount": 999999})
    assert r.status_code == 400