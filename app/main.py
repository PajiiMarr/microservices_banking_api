from fastapi import FastAPI
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from .database import Base, engine
from .routes import accounts, transfers
from .routes.transfers import limiter

Base.metadata.create_all(bind=engine)

app = FastAPI(title="SmartBank API", version="1.0.0")
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.include_router(accounts.router)
app.include_router(transfers.router)

@app.get("/")
def root():
    return {"service": "SmartBank API", "docs": "/docs"}