from __future__ import annotations

from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from app.models.income import IncomeFrequency


class IncomeSourceCreate(BaseModel):
    name: str
    amount: Decimal = Field(gt=0, decimal_places=2)
    frequency: IncomeFrequency = IncomeFrequency.monthly


class IncomeSourceUpdate(BaseModel):
    name: Optional[str] = None
    amount: Optional[Decimal] = Field(default=None, gt=0, decimal_places=2)
    frequency: Optional[IncomeFrequency] = None
    is_active: Optional[bool] = None


class IncomeSourceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    name: str
    amount: Decimal
    frequency: IncomeFrequency
    is_active: bool
