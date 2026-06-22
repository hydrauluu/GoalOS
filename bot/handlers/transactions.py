from __future__ import annotations

import re
from datetime import date

from aiogram import Router
from aiogram.types import Message

from bot.api_client import get_or_create_user, create_transaction, list_transactions
from bot.keyboards import main_menu

router = Router()

# Паттерны для парсинга суммы и описания
# Примеры: "потратил 500 на еду", "купил кофе за 150", "такси 300", "500 еда"
_PATTERNS = [
    # "потратил/купил/заплатил 500 на/за что-то"
    re.compile(
        r"(?:потратил|потратила|купил|купила|заплатил|заплатила|оплатил|оплатила)\s+"
        r"(\d+(?:[.,]\d{1,2})?)\s*(?:сом|som|kgs|руб|руб\.)?"
        r"(?:\s+(?:на|за)\s+(.+))?",
        re.IGNORECASE,
    ),
    # "что-то за/на 500"
    re.compile(
        r"(.+?)\s+(?:за|на)\s+(\d+(?:[.,]\d{1,2})?)\s*(?:сом|som|kgs|руб|руб\.)?$",
        re.IGNORECASE,
    ),
    # "500 еда" или просто "500"
    re.compile(
        r"^(\d+(?:[.,]\d{1,2})?)\s*(?:сом|som|kgs|руб|руб\.)?\s*(.*)$",
        re.IGNORECASE,
    ),
]


def parse_transaction(text: str) -> dict | None:
    """Пробуем распарсить текст в {amount, description}. None если не получилось."""
    text = text.strip()

    # Паттерн 1: глагол + сумма + описание
    m = _PATTERNS[0].search(text)
    if m:
        amount_str = m.group(1).replace(",", ".")
        description = (m.group(2) or "").strip() or None
        return {"amount": float(amount_str), "description": description}

    # Паттерн 2: описание + за/на + сумма
    m = _PATTERNS[1].search(text)
    if m:
        description = m.group(1).strip() or None
        amount_str = m.group(2).replace(",", ".")
        return {"amount": float(amount_str), "description": description}

    # Паттерн 3: просто число (возможно с описанием)
    m = _PATTERNS[2].match(text)
    if m:
        amount_str = m.group(1).replace(",", ".")
        description = (m.group(2) or "").strip() or None
        # игнорируем если описание выглядит как команда/кнопка
        if description and description.startswith(("/", "💸", "📋", "🎯", "💰", "ℹ️")):
            return None
        return {"amount": float(amount_str), "description": description}

    return None


@router.message(lambda m: m.text == "📋 Последние транзакции")
async def show_transactions(message: Message) -> None:
    user = message.from_user
    try:
        api_user = await get_or_create_user(user.id, user.username, user.first_name)
        data = await list_transactions(api_user["id"], limit=5)
    except Exception:
        await message.answer("⚠️ Не удалось загрузить транзакции.")
        return

    items = data.get("items", [])
    if not items:
        await message.answer("📭 Транзакций пока нет.\n\nНапиши, например: <i>потратил 500 на еду</i>", parse_mode="HTML")
        return

    lines = ["📋 <b>Последние транзакции:</b>\n"]
    for t in items:
        desc = t.get("description") or "без описания"
        lines.append(f"• {t['date']} — <b>{t['amount']} сом</b> — {desc}")

    total = data.get("total", 0)
    lines.append(f"\n<i>Всего записей: {total}</i>")
    await message.answer("\n".join(lines), parse_mode="HTML")


@router.message(lambda m: m.text == "💸 Добавить расход")
async def prompt_expense(message: Message) -> None:
    await message.answer(
        "Напиши сумму и описание в любом формате:\n\n"
        "<i>потратил 500 на еду\n"
        "такси 300\n"
        "кофе за 150</i>",
        parse_mode="HTML",
    )


@router.message(lambda m: m.text and not m.text.startswith("/") and parse_transaction(m.text) is not None)
async def handle_transaction_text(message: Message) -> None:
    parsed = parse_transaction(message.text)
    if not parsed:
        return

    user = message.from_user
    try:
        api_user = await get_or_create_user(user.id, user.username, user.first_name)
        payload = {
            "amount": str(parsed["amount"]),
            "description": parsed.get("description"),
            "date": date.today().isoformat(),
            "source": "telegram_text",
            "raw_input": message.text,
        }
        transaction = await create_transaction(api_user["id"], payload)
    except Exception as e:
        await message.answer(f"⚠️ Не удалось сохранить транзакцию: {e}")
        return

    desc = transaction.get("description") or "без описания"
    await message.answer(
        f"✅ Записано!\n\n"
        f"💸 <b>{transaction['amount']} сом</b> — {desc}\n"
        f"📅 {transaction['date']}",
        parse_mode="HTML",
        reply_markup=main_menu,
    )
