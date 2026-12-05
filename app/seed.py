from .database import SessionLocal, Base, engine
from . import models

def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    if db.query(models.Account).count() == 0:
        db.add_all([
            models.Account(owner="Alice", balance=50000.0),
            models.Account(owner="Bob", balance=25000.0),
            models.Account(owner="SmartBank Reserve", balance=1000000.0),
        ])
        db.commit()
    db.close()
    print("Seeded.")

if __name__ == "__main__":
    seed()