from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/accounts", tags=["accounts"])

@router.get("/{account_id}", response_model=schemas.AccountOut)
def get_account(account_id: int, db: Session = Depends(get_db)):
    acc = db.get(models.Account, account_id)
    if not acc:
        raise HTTPException(status_code=404, detail="Account not found")
    return acc