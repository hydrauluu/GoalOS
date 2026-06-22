from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="💸 Добавить расход"), KeyboardButton(text="📋 Последние транзакции")],
        [KeyboardButton(text="🎯 Мои цели"), KeyboardButton(text="💰 Доходы")],
        [KeyboardButton(text="ℹ️ Помощь")],
    ],
    resize_keyboard=True,
    input_field_placeholder="Или напиши 'потратил 500 на еду'",
)
