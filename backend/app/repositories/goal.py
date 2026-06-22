from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.goal import Goal, GoalContribution, GoalStatus
from app.schemas.goal import GoalCreate, GoalUpdate, GoalContributionCreate


class GoalRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_id(self, goal_id: int, user_id: int) -> Goal | None:
        result = await self.session.execute(
            select(Goal).where(Goal.id == goal_id, Goal.user_id == user_id)
        )
        return result.scalar_one_or_none()

    async def list_by_user(self, user_id: int, status: GoalStatus | None = None) -> list[Goal]:
        query = select(Goal).where(Goal.user_id == user_id)
        if status:
            query = query.where(Goal.status == status)
        result = await self.session.execute(query.order_by(Goal.created_at.desc()))
        return result.scalars().all()

    async def create(self, user_id: int, data: GoalCreate) -> Goal:
        goal = Goal(user_id=user_id, **data.model_dump())
        self.session.add(goal)
        await self.session.flush()
        await self.session.refresh(goal)
        return goal

    async def update(self, goal: Goal, data: GoalUpdate) -> Goal:
        for field, value in data.model_dump(exclude_none=True).items():
            setattr(goal, field, value)
        await self.session.flush()
        await self.session.refresh(goal)
        return goal

    async def add_contribution(self, goal: Goal, data: GoalContributionCreate) -> GoalContribution:
        contribution = GoalContribution(goal_id=goal.id, **data.model_dump())
        goal.current_amount += data.amount
        self.session.add(contribution)
        await self.session.flush()
        await self.session.refresh(contribution)
        # автоматически закрываем цель если достигли
        if goal.current_amount >= goal.target_amount:
            goal.status = GoalStatus.completed
        await self.session.flush()
        return contribution
