import enum
from datetime import datetime, date
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String, Numeric, Date, DateTime, Float, Text
from sqlalchemy import Enum as SAEnum
from sqlalchemy import func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base, TimestampMixin

if TYPE_CHECKING:
    from .user import User
    from .category import Category


class TransactionSource(str, enum.Enum):
    telegram_text = "telegram_text"   # пользователь написал текстом
    telegram_voice = "telegram_voice" # голосовое сообщение
    manual = "manual"                 # ручной ввод через меню
    receipt_ocr = "receipt_ocr"       # OCR чека (Phase 4)
    bank_import = "bank_import"       # импорт из банка (Phase 4)


class Transaction(Base, TimestampMixin):
    __tablename__ = "transactions"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    category_id: Mapped[int | None] = mapped_column(ForeignKey("categories.id", ondelete="SET NULL"), index=True)

    amount: Mapped[Decimal] = mapped_column(Numeric(14, 2), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    merchant: Mapped[str | None] = mapped_column(String(256))
    date: Mapped[date] = mapped_column(Date, nullable=False, index=True)

    source: Mapped[TransactionSource] = mapped_column(
        SAEnum(TransactionSource, name="transaction_source"),
        default=TransactionSource.telegram_text,
        nullable=False,
    )
    # уверенность AI в категоризации [0.0 - 1.0]
    ai_confidence: Mapped[float | None] = mapped_column(Float)
    # исходный текст от пользователя — для дообучения / отладки
    raw_input: Mapped[str | None] = mapped_column(Text)

    user: Mapped["User"] = relationship(back_populates="transactions")
    category: Mapped["Category | None"] = relationship(back_populates="transactions")

    def __repr__(self) -> str:
        return f"<Transaction id={self.id} amount={self.amount} date={self.date}>"
