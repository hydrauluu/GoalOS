from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Numeric, SmallInteger, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base, TimestampMixin

if TYPE_CHECKING:
    from .user import User
    from .category import Category


class Budget(Base, TimestampMixin):
    __tablename__ = "budgets"
    __table_args__ = (
        # один бюджет на категорию у одного пользователя
        UniqueConstraint("user_id", "category_id", name="uq_budget_user_category"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id", ondelete="CASCADE"), nullable=False)

    # процент от дохода (0-100). Сумму считает Finance Engine.
    percentage: Mapped[int | None] = mapped_column(SmallInteger)
    # явный лимит в валюте пользователя
    monthly_limit: Mapped[Decimal | None] = mapped_column(Numeric(14, 2))

    user: Mapped["User"] = relationship(back_populates="budgets")
    category: Mapped["Category"] = relationship(back_populates="budgets")

    def __repr__(self) -> str:
        return f"<Budget id={self.id} user_id={self.user_id} category_id={self.category_id}>"
