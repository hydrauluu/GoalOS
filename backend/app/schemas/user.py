from __future__ import annotations

from typing import Optional
from pydantic import BaseModel, ConfigDict


class UserCreate(BaseModel):
    telegram_id: int
    username: Optional[str] = None
    first_name: Optional[str] = None
    currency: str = "KGS"
    timezone: str = "Asia/Bishkek"


class UserUpdate(BaseModel):
    username: Optional[str] = None
    first_name: Optional[str] = None
    currency: Optional[str] = None
    timezone: Optional[str] = None


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    telegram_id: int
    username: Optional[str]
    first_name: Optional[str]
    currency: str
    timezone: str
    is_active: bool
