from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_session
from app.repositories.transaction import TransactionRepository
from app.repositories.user import UserRepository
from app.schemas.transaction import (
    TransactionCreate,
    TransactionUpdate,
    TransactionResponse,
    TransactionListResponse,
)

router = APIRouter(prefix="/users/{user_id}/transactions", tags=["transactions"])


async def get_user_or_404(user_id: int, session: AsyncSession):
    user = await UserRepository(session).get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


@router.get("/", response_model=TransactionListResponse)
async def list_transactions(
    user_id: int,
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
    date_from: date | None = None,
    date_to: date | None = None,
    category_id: int | None = None,
    session: AsyncSession = Depends(get_session),
) -> TransactionListResponse:
    await get_user_or_404(user_id, session)
    repo = TransactionRepository(session)
    items, total = await repo.list_by_user(
        user_id=user_id,
        limit=limit,
        offset=offset,
        date_from=date_from,
        date_to=date_to,
        category_id=category_id,
    )
    return TransactionListResponse(
        items=[TransactionResponse.model_validate(t) for t in items],
        total=total,
    )


@router.post("/", response_model=TransactionResponse, status_code=status.HTTP_201_CREATED)
async def create_transaction(
    user_id: int,
    data: TransactionCreate,
    session: AsyncSession = Depends(get_session),
) -> TransactionResponse:
    await get_user_or_404(user_id, session)
    repo = TransactionRepository(session)
    transaction = await repo.create(user_id=user_id, data=data)
    return TransactionResponse.model_validate(transaction)


@router.patch("/{transaction_id}", response_model=TransactionResponse)
async def update_transaction(
    user_id: int,
    transaction_id: int,
    data: TransactionUpdate,
    session: AsyncSession = Depends(get_session),
) -> TransactionResponse:
    await get_user_or_404(user_id, session)
    repo = TransactionRepository(session)
    transaction = await repo.get_by_id(transaction_id, user_id)
    if not transaction:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Transaction not found")
    transaction = await repo.update(transaction, data)
    return TransactionResponse.model_validate(transaction)


@router.delete("/{transaction_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_transaction(
    user_id: int,
    transaction_id: int,
    session: AsyncSession = Depends(get_session),
) -> None:
    await get_user_or_404(user_id, session)
    repo = TransactionRepository(session)
    transaction = await repo.get_by_id(transaction_id, user_id)
    if not transaction:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Transaction not found")
    await repo.delete(transaction)
