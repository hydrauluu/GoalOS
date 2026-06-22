from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_session
from app.repositories.income import IncomeRepository
from app.repositories.user import UserRepository
from app.schemas.income import IncomeSourceCreate, IncomeSourceUpdate, IncomeSourceResponse

router = APIRouter(prefix="/users/{user_id}/income", tags=["income"])


async def get_user_or_404(user_id: int, session: AsyncSession):
    user = await UserRepository(session).get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


@router.get("/", response_model=list[IncomeSourceResponse])
async def list_income(
    user_id: int,
    active_only: bool = Query(default=False),
    session: AsyncSession = Depends(get_session),
) -> list[IncomeSourceResponse]:
    await get_user_or_404(user_id, session)
    sources = await IncomeRepository(session).list_by_user(user_id, active_only=active_only)
    return [IncomeSourceResponse.model_validate(s) for s in sources]


@router.post("/", response_model=IncomeSourceResponse, status_code=status.HTTP_201_CREATED)
async def create_income(
    user_id: int,
    data: IncomeSourceCreate,
    session: AsyncSession = Depends(get_session),
) -> IncomeSourceResponse:
    await get_user_or_404(user_id, session)
    source = await IncomeRepository(session).create(user_id=user_id, data=data)
    return IncomeSourceResponse.model_validate(source)


@router.patch("/{income_id}", response_model=IncomeSourceResponse)
async def update_income(
    user_id: int,
    income_id: int,
    data: IncomeSourceUpdate,
    session: AsyncSession = Depends(get_session),
) -> IncomeSourceResponse:
    await get_user_or_404(user_id, session)
    repo = IncomeRepository(session)
    source = await repo.get_by_id(income_id, user_id)
    if not source:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Income source not found")
    source = await repo.update(source, data)
    return IncomeSourceResponse.model_validate(source)


@router.delete("/{income_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_income(
    user_id: int,
    income_id: int,
    session: AsyncSession = Depends(get_session),
) -> None:
    await get_user_or_404(user_id, session)
    repo = IncomeRepository(session)
    source = await repo.get_by_id(income_id, user_id)
    if not source:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Income source not found")
    await repo.delete(source)
