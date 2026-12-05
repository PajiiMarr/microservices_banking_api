from fastapi.testclient import TestClient
from app.main import app
from app.database import Base, engine, SessionLocal
from app import models

client = TestClient(app)

def setup_module():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    db.add_all([
        models.Account(owner="Alice", balance=1000.0),
        models.Account(owner="Bob", balance=500.0),
    ])
    db.commit(); db.close()

def test_get_account():
    r = client.get("/accounts/1")
    assert r.status_code == 200
    assert r.json()["owner"] == "Alice"

def test_get_account_404():
    assert client.get("/accounts/999").status_code == 404