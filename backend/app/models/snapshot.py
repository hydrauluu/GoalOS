from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Numeric, SmallInteger, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base, TimestampMixin

if TYPE_CHECKING:
    from .user import User


class FinancialSnapshot(Base, TimestampMixin):
    """
    Ежемесячный срез финансового состояния пользователя.
    Finance Engine рассчитывает и сохраняет его в конце каждого месяца.
    Используется для трендов, графиков, сравнения план/факт.
    """

    __tablename__ = "financial_snapshots"
    __table_args__ = (
        UniqueConstraint("user_id", "year", "month", name="uq_snapshot_user_period"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)

    year: Mapped[int] = mapped_column(SmallInteger, nullable=False)
    month: Mapped[int] = mapped_column(SmallInteger, nullable=False)  # 1-12

    # факт
    total_income: Mapped[Decimal] = mapped_column(Numeric(14, 2), nullable=False)
    total_expenses: Mapped[Decimal] = mapped_column(Numeric(14, 2), nullable=False)
    total_savings: Mapped[Decimal] = mapped_column(Numeric(14, 2), nullable=False)

    # план (из Budget)
    planned_expenses: Mapped[Decimal | None] = mapped_column(Numeric(14, 2))
    planned_savings: Mapped[Decimal | None] = mapped_column(Numeric(14, 2))

    # суммарный прогресс по целям на конец месяца
    goals_total_saved: Mapped[Decimal | None] = mapped_column(Numeric(14, 2))

    user: Mapped["User"] = relationship(back_populates="snapshots")

    def __repr__(self) -> str:
        return f"<FinancialSnapshot user_id={self.user_id} {self.year}-{self.month:02d}>"
