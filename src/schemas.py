from pydantic import BaseModel, Field, validator
from datetime import datetime
from typing import Literal


class UserLogin(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: str | None = None


class TransactionCreate(BaseModel):
    type: Literal["deposit", "withdraw"]
    amount: float = Field(gt=0, description="Amount must be greater than 0")
    
    @validator('amount')
    def validate_amount(cls, v):
        if v <= 0:
            raise ValueError('Amount must be positive')
        return round(v, 2)


class TransactionResponse(BaseModel):
    id: int
    user_id: int
    type: str
    amount: float
    timestamp: datetime
    
    class Config:
        from_attributes = True


class TransactionResult(BaseModel):
    message: str
    new_balance: float
    transaction: TransactionResponse


class UserBalance(BaseModel):
    username: str
    balance: float
