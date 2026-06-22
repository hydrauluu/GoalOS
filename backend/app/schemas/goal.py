from __future__ import annotations

from datetime import date
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from app.models.goal import GoalStatus


class GoalCreate(BaseModel):
    name: str
    description: Optional[str] = None
    target_amount: Decimal = Field(gt=0, decimal_places=2)
    deadline: Optional[date] = None


class GoalUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    target_amount: Optional[Decimal] = Field(default=None, gt=0, decimal_places=2)
    deadline: Optional[date] = None
    status: Optional[GoalStatus] = None


class GoalResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    name: str
    description: Optional[str]
    target_amount: Decimal
    current_amount: Decimal
    deadline: Optional[date]
    status: GoalStatus
    progress_pct: float


class GoalContributionCreate(BaseModel):
    amount: Decimal = Field(gt=0, decimal_places=2)
    date: date
    note: Optional[str] = None


class GoalContributionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    goal_id: int
    amount: Decimal
    date: date
    note: Optional[str]
