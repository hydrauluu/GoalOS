from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_session
from app.repositories.budget import BudgetRepository
from app.repositories.user import UserRepository
from app.schemas.budget import BudgetCreate, BudgetUpdate, BudgetResponse

router = APIRouter(prefix="/users/{user_id}/budgets", tags=["budgets"])


async def get_user_or_404(user_id: int, session: AsyncSession):
    user = await UserRepository(session).get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


@router.get("/", response_model=list[BudgetResponse])
async def list_budgets(
    user_id: int,
    session: AsyncSession = Depends(get_session),
) -> list[BudgetResponse]:
    await get_user_or_404(user_id, session)
    budgets = await BudgetRepository(session).list_by_user(user_id)
    return [BudgetResponse.model_validate(b) for b in budgets]


@router.post("/", response_model=BudgetResponse, status_code=status.HTTP_201_CREATED)
async def create_budget(
    user_id: int,
    data: BudgetCreate,
    session: AsyncSession = Depends(get_session),
) -> BudgetResponse:
    await get_user_or_404(user_id, session)
    repo = BudgetRepository(session)
    existing = await repo.get_by_category(user_id, data.category_id)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Budget for category_id={data.category_id} already exists",
        )
    budget = await repo.create(user_id=user_id, data=data)
    return BudgetResponse.model_validate(budget)


@router.patch("/{budget_id}", response_model=BudgetResponse)
async def update_budget(
    user_id: int,
    budget_id: int,
    data: BudgetUpdate,
    session: AsyncSession = Depends(get_session),
) -> BudgetResponse:
    await get_user_or_404(user_id, session)
    repo = BudgetRepository(session)
    budget = await repo.get_by_id(budget_id, user_id)
    if not budget:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Budget not found")
    budget = await repo.update(budget, data)
    return BudgetResponse.model_validate(budget)


@router.delete("/{budget_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_budget(
    user_id: int,
    budget_id: int,
    session: AsyncSession = Depends(get_session),
) -> None:
    await get_user_or_404(user_id, session)
    repo = BudgetRepository(session)
    budget = await repo.get_by_id(budget_id, user_id)
    if not budget:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Budget not found")
    await repo.delete(budget)
