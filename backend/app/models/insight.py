import enum
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String, Text, Boolean
from sqlalchemy import Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base, TimestampMixin

if TYPE_CHECKING:
    from .user import User


class InsightType(str, enum.Enum):
    weekly_report = "weekly_report"
    budget_deviation = "budget_deviation"
    goal_projection = "goal_projection"
    spending_pattern = "spending_pattern"
    recommendation = "recommendation"
    anomaly = "anomaly"


class AIInsight(Base, TimestampMixin):
    __tablename__ = "ai_insights"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)

    type: Mapped[InsightType] = mapped_column(
        SAEnum(InsightType, name="insight_type"),
        nullable=False,
        index=True,
    )
    # читаемый текст — то, что показываем пользователю в Telegram
    content: Mapped[str] = mapped_column(Text, nullable=False)
    # сырой JSON-ответ от LLM (для отладки и переиспользования)
    raw_llm_response: Mapped[str | None] = mapped_column(Text)
    # прочитал ли пользователь инсайт
    is_read: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    user: Mapped["User"] = relationship(back_populates="insights")

    def __repr__(self) -> str:
        return f"<AIInsight id={self.id} type={self.type} user_id={self.user_id}>"
