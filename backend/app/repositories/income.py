from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.income import IncomeSource
from app.schemas.income import IncomeSourceCreate, IncomeSourceUpdate


class IncomeRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_id(self, income_id: int, user_id: int) -> IncomeSource | None:
        result = await self.session.execute(
            select(IncomeSource).where(IncomeSource.id == income_id, IncomeSource.user_id == user_id)
        )
        return result.scalar_one_or_none()

    async def list_by_user(self, user_id: int, active_only: bool = False) -> list[IncomeSource]:
        query = select(IncomeSource).where(IncomeSource.user_id == user_id)
        if active_only:
            query = query.where(IncomeSource.is_active == True)
        result = await self.session.execute(query.order_by(IncomeSource.created_at.desc()))
        return result.scalars().all()

    async def create(self, user_id: int, data: IncomeSourceCreate) -> IncomeSource:
        income = IncomeSource(user_id=user_id, **data.model_dump())
        self.session.add(income)
        await self.session.flush()
        await self.session.refresh(income)
        return income

    async def update(self, income: IncomeSource, data: IncomeSourceUpdate) -> IncomeSource:
        for field, value in data.model_dump(exclude_none=True).items():
            setattr(income, field, value)
        await self.session.flush()
        await self.session.refresh(income)
        return income

    async def delete(self, income: IncomeSource) -> None:
        await self.session.delete(income)
        await self.session.flush()
