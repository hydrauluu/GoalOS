from __future__ import annotations

from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, model_validator


class BudgetCreate(BaseModel):
    category_id: int
    percentage: Optional[int] = Field(default=None, ge=1, le=100)
    monthly_limit: Optional[Decimal] = Field(default=None, gt=0, decimal_places=2)

    @model_validator(mode="after")
    def at_least_one(self) -> BudgetCreate:
        if self.percentage is None and self.monthly_limit is None:
            raise ValueError("Укажи либо percentage, либо monthly_limit")
        return self


class BudgetUpdate(BaseModel):
    percentage: Optional[int] = Field(default=None, ge=1, le=100)
    monthly_limit: Optional[Decimal] = Field(default=None, gt=0, decimal_places=2)


class BudgetResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    category_id: int
    percentage: Optional[int]
    monthly_limit: Optional[Decimal]
