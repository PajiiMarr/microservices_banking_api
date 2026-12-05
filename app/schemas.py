from pydantic import BaseModel, Field

class AccountOut(BaseModel):
    id: int
    owner: str
    balance: float
    class Config:
        from_attributes = True

class TransferIn(BaseModel):
    from_account: int
    to_account: int
    amount: float = Field(gt=0)

class TransferOut(BaseModel):
    transaction_id: int
    status: str
    flagged: bool