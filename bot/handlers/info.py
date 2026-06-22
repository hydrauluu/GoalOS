from __future__ import annotations

from aiogram import Router
from aiogram.types import Message

from bot.api_client import get_or_create_user, list_goals, list_income

router = Router()


@router.message(lambda m: m.text == "🎯 Мои цели")
async def show_goals(message: Message) -> None:
    user = message.from_user
    try:
        api_user = await get_or_create_user(user.id, user.username, user.first_name)
        goals = await list_goals(api_user["id"])
    except Exception:
        await message.answer("⚠️ Не удалось загрузить цели.")
        return

    if not goals:
        await message.answer("🎯 Целей пока нет.\n\nДобавь их через веб-интерфейс или API.")
        return

    lines = ["🎯 <b>Твои цели:</b>\n"]
    for g in goals:
        bar = _progress_bar(g["progress_pct"])
        lines.append(
            f"<b>{g['name']}</b>\n"
            f"{bar} {g['progress_pct']:.1f}%\n"
            f"{g['current_amount']} / {g['target_amount']} сом\n"
        )

    await message.answer("\n".join(lines), parse_mode="HTML")


@router.message(lambda m: m.text == "💰 Доходы")
async def show_income(message: Message) -> None:
    user = message.from_user
    try:
        api_user = await get_or_create_user(user.id, user.username, user.first_name)
        sources = await list_income(api_user["id"])
    except Exception:
        await message.answer("⚠️ Не удалось загрузить доходы.")
        return

    if not sources:
        await message.answer("💰 Источников дохода пока нет.")
        return

    total = sum(float(s["amount"]) for s in sources)
    lines = ["💰 <b>Активные источники дохода:</b>\n"]
    for s in sources:
        freq = {"monthly": "в месяц", "weekly": "в неделю", "biweekly": "раз в 2 нед.", "one_time": "разово"}.get(
            s["frequency"], s["frequency"]
        )
        lines.append(f"• {s['name']} — <b>{s['amount']} сом</b> {freq}")

    lines.append(f"\n<b>Итого: {total:.0f} сом/мес</b>")
    await message.answer("\n".join(lines), parse_mode="HTML")


def _progress_bar(pct: float, length: int = 10) -> str:
    filled = int(min(pct, 100) / 100 * length)
    return "█" * filled + "░" * (length - filled)
