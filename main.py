
import os
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder

TOKEN = os.getenv("BOT_TOKEN")

dp = Dispatcher()

DATA = {
    "Человек и общество": {
        "Человек": {
            "definition": "Человек — биосоциальное существо, обладающее сознанием, речью и способностью к деятельности.",
            "example": "Человек учится, общается и создаёт новые предметы.",
            "signs": "Биологические и социальные признаки.",
            "functions": "Сознательная деятельность, общение, познание."
        }
    },
    "Экономика": {
        "Экономика": {
            "definition": "Экономика — хозяйственная деятельность общества, связанная с производством, распределением, обменом и потреблением благ.",
            "example": "Предприятие производит товары и продаёт их покупателям.",
            "signs": "Ограниченность ресурсов, потребности, выбор.",
            "functions": "Производство, распределение, обмен и потребление."
        }
    },
    "Социальные отношения": {
        "Социальная группа": {
            "definition": "Социальная группа — совокупность людей, объединённых общими признаками и взаимодействием.",
            "example": "Класс школьников или семья.",
            "signs": "Общие интересы, взаимодействие, принадлежность.",
            "functions": "Общение, социализация, взаимная поддержка."
        }
    },
    "Политика": {
        "Государство": {
            "definition": "Государство — особая организация политической власти, управляющая обществом на определённой территории.",
            "example": "Государство принимает законы и собирает налоги.",
            "signs": "Территория, публичная власть, суверенитет, налоги.",
            "functions": "Внутренние и внешние функции."
        }
    },
    "Право": {
        "Право": {
            "definition": "Право — система общеобязательных правил поведения, установленных или признанных государством.",
            "example": "Правила дорожного движения обязательны для участников движения.",
            "signs": "Общеобязательность, формальная определённость, связь с государством.",
            "functions": "Регулятивная и охранительная."
        }
    }
}


def main_keyboard():
    kb = InlineKeyboardBuilder()
    for category in DATA:
        kb.button(text=category, callback_data=f"cat:{category}")
    kb.adjust(1)
    return kb.as_markup()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Привет! 📚\n"
        "Это справочник по обществознанию для подготовки к ЕГЭ.\n\n"
        "Выбери раздел:",
        reply_markup=main_keyboard()
    )


@dp.callback_query(F.data.startswith("cat:"))
async def show_category(callback: CallbackQuery):
    category = callback.data[4:]
    kb = InlineKeyboardBuilder()

    for term in DATA[category]:
        kb.button(text=term, callback_data=f"term:{category}:{term}")

    kb.button(text="⬅️ Назад к разделам", callback_data="back")
    kb.adjust(1)

    await callback.message.edit_text(
        f"📖 Раздел: {category}\nВыбери термин:",
        reply_markup=kb.as_markup()
    )
    await callback.answer()


@dp.callback_query(F.data.startswith("term:"))
async def show_term(callback: CallbackQuery):
    _, category, term = callback.data.split(":", 2)
    item = DATA[category][term]

    text = (
        f"📚 <b>{term}</b>\n\n"
        f"<b>Определение:</b> {item['definition']}\n\n"
        f"<b>Пример:</b> {item['example']}\n\n"
        f"<b>Признаки:</b> {item['signs']}\n\n"
        f"<b>Функции:</b> {item['functions']}"
    )

    kb = InlineKeyboardBuilder()
    kb.button(text="⬅️ К терминам", callback_data=f"cat:{category}")
    await callback.message.edit_text(text, reply_markup=kb.as_markup())
    await callback.answer()


@dp.callback_query(F.data == "back")
async def go_back(callback: CallbackQuery):
    await callback.message.edit_text(
        "Выбери раздел:",
        reply_markup=main_keyboard()
    )
    await callback.answer()


async def main():
    if not TOKEN:
        raise RuntimeError("Не задан токен BOT_TOKEN")

    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
