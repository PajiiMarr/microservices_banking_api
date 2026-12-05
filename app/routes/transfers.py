from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from slowapi import Limiter
from slowapi.util import get_remote_address
from ..database import get_db
from .. import models, schemas
from ..middleware.fraud_check import is_suspicious

router = APIRouter(prefix="/transfer", tags=["transfers"])
limiter = Limiter(key_func=get_remote_address)

@router.post("", response_model=schemas.TransferOut)
@limiter.limit("5/minute")
def transfer(request: Request, payload: schemas.TransferIn, db: Session = Depends(get_db)):
    src = db.get(models.Account, payload.from_account)
    dst = db.get(models.Account, payload.to_account)
    if not src or not dst:
        raise HTTPException(status_code=404, detail="Account not found")
    if src.balance < payload.amount:
        raise HTTPException(status_code=400, detail="Insufficient funds")

    flagged = is_suspicious(payload.amount)
    src.balance -= payload.amount
    dst.balance += payload.amount

    tx = models.Transaction(
        from_account=src.id, to_account=dst.id,
        amount=payload.amount, flagged=int(flagged),
    )
    db.add(tx)
    db.commit()
    db.refresh(tx)

    return schemas.TransferOut(
        transaction_id=tx.id,
        status="flagged" if flagged else "completed",
        flagged=flagged,
    )