from __future__ import annotations

from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from bot.api_client import get_or_create_user
from bot.keyboards import main_menu

router = Router()


@router.message(Command("start"))
async def cmd_start(message: Message) -> None:
    user = message.from_user
    try:
        await get_or_create_user(
            telegram_id=user.id,
            username=user.username,
            first_name=user.first_name,
        )
    except Exception:
        await message.answer("⚠️ Не удалось подключиться к серверу. Попробуй позже.")
        return

    await message.answer(
        f"👋 Привет, {user.first_name or 'друг'}!\n\n"
        "Я GoalOS — твой личный финансовый помощник.\n\n"
        "Что умею:\n"
        "• Записывать расходы текстом — просто напиши <i>потратил 500 на еду</i>\n"
        "• Показывать статистику и последние транзакции\n"
        "• Отслеживать цели и доходы\n\n"
        "Выбери действие в меню 👇",
        reply_markup=main_menu,
        parse_mode="HTML",
    )


@router.message(Command("help"))
@router.message(lambda m: m.text == "ℹ️ Помощь")
async def cmd_help(message: Message) -> None:
    await message.answer(
        "📖 <b>Как пользоваться GoalOS</b>\n\n"
        "<b>Добавить расход текстом:</b>\n"
        "Просто напиши в свободной форме:\n"
        "  • <i>потратил 500 на еду</i>\n"
        "  • <i>купил кофе за 150</i>\n"
        "  • <i>такси 300</i>\n\n"
        "<b>Команды:</b>\n"
        "/start — главное меню\n"
        "/help — эта справка\n\n"
        "<b>Кнопки меню:</b>\n"
        "💸 Добавить расход — пошаговый ввод\n"
        "📋 Последние транзакции — история\n"
        "🎯 Мои цели — прогресс по целям\n"
        "💰 Доходы — активные источники дохода",
        parse_mode="HTML",
        reply_markup=main_menu,
    )
