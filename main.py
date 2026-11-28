import asyncio
import logging
import random
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import (
    ReplyKeyboardMarkup, KeyboardButton,
    InlineKeyboardMarkup, InlineKeyboardButton
)
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = "8993044495:AAH24HwLvePPfulGaxACsjAdqZHjq9K2QNs"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


class NumberState(StatesGroup):
    waiting_for_number = State()


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Бот запущен! Доступные команды:\n/task1\n/task2\n/numbers\n/task4\n/task5")


@dp.message(Command("task1"))
async def task1_handler(message: types.Message):
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Привет"), KeyboardButton(text="Пока")],
            [KeyboardButton(text="Как дела?")]
        ],
        resize_keyboard=True
    )
    await message.answer("Выберите действие", reply_markup=kb)


@dp.message(F.text == "Привет")
async def reply_hello(message: types.Message):
    await message.answer("Привет! Рад тебя видеть.")


@dp.message(F.text == "Пока")
async def reply_bye(message: types.Message):
    await message.answer("До скорой встречи!")


@dp.message(F.text == "Как дела?")
async def reply_how_are_you(message: types.Message):
    await message.answer("У меня всё отлично, работаю на полную мощность!")


@dp.message(Command("task2"))
async def task2_handler(message: types.Message):
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="🟥"),
                KeyboardButton(text="🟩"),
                KeyboardButton(text="🟦")
            ]
        ],
        resize_keyboard=True
    )
    await message.answer("Выберите цвет:", reply_markup=kb)


@dp.message(F.text.in_(["🟥", "🟩", "🟦"]))
async def color_chosen(message: types.Message):
    await message.answer(f"Вы выбрали цвет: {message.text}")


@dp.message(Command("numbers"))
async def cmd_numbers(message: types.Message, state: FSMContext):
    await message.answer("Введите число (количество кнопок):")
    await state.set_state(NumberState.waiting_for_number)


@dp.message(NumberState.waiting_for_number)
async def generate_random_buttons(message: types.Message, state: FSMContext):
    if not message.text or not message.text.isdigit():
        await message.answer("Пожалуйста, введите корректное целое число.")
        return

    count = int(message.text)
    if count <= 0 or count > 50:
        await message.answer("Введите число от 1 до 50.")
        return

    builder = ReplyKeyboardBuilder()
    for _ in range(count):
        random_num = str(random.randint(1, 100))
        builder.add(KeyboardButton(text=random_num))

    builder.adjust(4)

    await message.answer(
        f"Вот ваши {count} случайных кнопок:",
        reply_markup=builder.as_markup(resize_keyboard=True)
    )
    await state.clear()


@dp.message(Command("task4"))
async def task4_handler(message: types.Message):
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Python", callback_data="lang_Python")],
            [InlineKeyboardButton(text="Java", callback_data="lang_Java")],
            [InlineKeyboardButton(text="JavaScript", callback_data="lang_JavaScript")]
        ]
    )
    await message.answer("Выберите язык программирования", reply_markup=kb)


@dp.callback_query(F.data.startswith("lang_"))
async def lang_callback(callback: types.CallbackQuery):
    language = callback.data.removeprefix("lang_")
    await callback.message.answer(f"Вы выбрали {language}")
    await callback.answer()


@dp.message(Command("task5"))
async def task5_handler(message: types.Message):
    builder = InlineKeyboardBuilder()
    for i in range(1, 7):
        builder.add(InlineKeyboardButton(text=str(i), callback_data=f"num_{i}"))

    builder.adjust(3)

    await message.answer("Нажмите на любую цифру:", reply_markup=builder.as_markup())


@dp.callback_query(F.data.startswith("num_"))
async def num_callback(callback: types.CallbackQuery):
    number = callback.data.removeprefix("num_")
    await callback.message.answer(f"Вы нажали на кнопку {number}")
    await callback.answer()


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
