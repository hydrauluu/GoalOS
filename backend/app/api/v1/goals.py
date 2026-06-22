from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_session
from app.models.goal import GoalStatus
from app.repositories.goal import GoalRepository
from app.repositories.user import UserRepository
from app.schemas.goal import (
    GoalCreate, GoalUpdate, GoalResponse,
    GoalContributionCreate, GoalContributionResponse,
)

router = APIRouter(prefix="/users/{user_id}/goals", tags=["goals"])


async def get_user_or_404(user_id: int, session: AsyncSession):
    user = await UserRepository(session).get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


@router.get("/", response_model=list[GoalResponse])
async def list_goals(
    user_id: int,
    status: GoalStatus | None = Query(default=None),
    session: AsyncSession = Depends(get_session),
) -> list[GoalResponse]:
    await get_user_or_404(user_id, session)
    goals = await GoalRepository(session).list_by_user(user_id, status=status)
    return [GoalResponse.model_validate(g) for g in goals]


@router.post("/", response_model=GoalResponse, status_code=status.HTTP_201_CREATED)
async def create_goal(
    user_id: int,
    data: GoalCreate,
    session: AsyncSession = Depends(get_session),
) -> GoalResponse:
    await get_user_or_404(user_id, session)
    goal = await GoalRepository(session).create(user_id=user_id, data=data)
    return GoalResponse.model_validate(goal)


@router.patch("/{goal_id}", response_model=GoalResponse)
async def update_goal(
    user_id: int,
    goal_id: int,
    data: GoalUpdate,
    session: AsyncSession = Depends(get_session),
) -> GoalResponse:
    await get_user_or_404(user_id, session)
    repo = GoalRepository(session)
    goal = await repo.get_by_id(goal_id, user_id)
    if not goal:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Goal not found")
    goal = await repo.update(goal, data)
    return GoalResponse.model_validate(goal)


@router.post("/{goal_id}/contributions", response_model=GoalContributionResponse, status_code=status.HTTP_201_CREATED)
async def add_contribution(
    user_id: int,
    goal_id: int,
    data: GoalContributionCreate,
    session: AsyncSession = Depends(get_session),
) -> GoalContributionResponse:
    await get_user_or_404(user_id, session)
    repo = GoalRepository(session)
    goal = await repo.get_by_id(goal_id, user_id)
    if not goal:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Goal not found")
    if goal.status != GoalStatus.active:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Goal is not active")
    contribution = await repo.add_contribution(goal, data)
    return GoalContributionResponse.model_validate(contribution)
