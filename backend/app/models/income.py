import enum
from typing import TYPE_CHECKING
from decimal import Decimal

from sqlalchemy import ForeignKey, String, Numeric, Boolean
from sqlalchemy import Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base, TimestampMixin

if TYPE_CHECKING:
    from .user import User


class IncomeFrequency(str, enum.Enum):
    monthly = "monthly"
    weekly = "weekly"
    biweekly = "biweekly"
    one_time = "one_time"


class IncomeSource(Base, TimestampMixin):
    __tablename__ = "income_sources"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(128), nullable=False)
    amount: Mapped[Decimal] = mapped_column(Numeric(14, 2), nullable=False)
    frequency: Mapped[IncomeFrequency] = mapped_column(
        SAEnum(IncomeFrequency, name="income_frequency"),
        default=IncomeFrequency.monthly,
        nullable=False,
    )
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    user: Mapped["User"] = relationship(back_populates="income_sources")

    def __repr__(self) -> str:
        return f"<IncomeSource id={self.id} name={self.name!r} amount={self.amount}>"
