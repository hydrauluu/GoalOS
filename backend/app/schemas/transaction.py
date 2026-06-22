from __future__ import annotations

from datetime import date
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from app.models.transaction import TransactionSource


class TransactionCreate(BaseModel):
    category_id: Optional[int] = None
    amount: Decimal = Field(gt=0, decimal_places=2)
    description: Optional[str] = None
    merchant: Optional[str] = None
    date: date
    source: TransactionSource = TransactionSource.manual
    raw_input: Optional[str] = None


class TransactionUpdate(BaseModel):
    category_id: Optional[int] = None
    amount: Optional[Decimal] = Field(default=None, gt=0, decimal_places=2)
    description: Optional[str] = None
    merchant: Optional[str] = None
    date: Optional[date] = None


class TransactionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    category_id: Optional[int]
    amount: Decimal
    description: Optional[str]
    merchant: Optional[str]
    date: date
    source: TransactionSource
    ai_confidence: Optional[float]


class TransactionListResponse(BaseModel):
    items: list[TransactionResponse]
    total: int
