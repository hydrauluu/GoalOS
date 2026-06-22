from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.budget import Budget
from app.schemas.budget import BudgetCreate, BudgetUpdate


class BudgetRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_id(self, budget_id: int, user_id: int) -> Budget | None:
        result = await self.session.execute(
            select(Budget).where(Budget.id == budget_id, Budget.user_id == user_id)
        )
        return result.scalar_one_or_none()

    async def get_by_category(self, user_id: int, category_id: int) -> Budget | None:
        result = await self.session.execute(
            select(Budget).where(Budget.user_id == user_id, Budget.category_id == category_id)
        )
        return result.scalar_one_or_none()

    async def list_by_user(self, user_id: int) -> list[Budget]:
        result = await self.session.execute(
            select(Budget).where(Budget.user_id == user_id)
        )
        return result.scalars().all()

    async def create(self, user_id: int, data: BudgetCreate) -> Budget:
        budget = Budget(user_id=user_id, **data.model_dump())
        self.session.add(budget)
        await self.session.flush()
        await self.session.refresh(budget)
        return budget

    async def update(self, budget: Budget, data: BudgetUpdate) -> Budget:
        for field, value in data.model_dump(exclude_none=True).items():
            setattr(budget, field, value)
        await self.session.flush()
        await self.session.refresh(budget)
        return budget

    async def delete(self, budget: Budget) -> None:
        await self.session.delete(budget)
        await self.session.flush()
