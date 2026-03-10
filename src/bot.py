from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from src.config import TELEGRAM_BOT_TOKEN
from src.groq_client import get_groq_response

# Инициализация бота
bot = Bot(token=TELEGRAM_BOT_TOKEN)
dp = Dispatcher()

# Хранилище истории переписки для каждого пользователя (в памяти)
# В продакшене лучше использовать базу данных
user_history = {}


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    """Обработка команды /start"""
    user_history[message.from_user.id] = []  # Очищаем историю
    await message.answer("👋 Привет! Я AI-бот на базе Groq. Задай мне любой вопрос!")


@dp.message()
async def handle_message(message: types.Message):
    """Обработка обычных сообщений"""
    user_id = message.from_user.id

    # Отправляем статус "печатает..."
    await bot.send_chat_action(chat_id=message.chat.id, action="typing")

    # Получаем историю или создаем новую
    history = user_history.get(user_id, [])

    # Получаем ответ от Groq
    response = await get_groq_response(message.text, history)

    # Сохраняем историю (сообщение пользователя + ответ бота)
    user_history[user_id] = history + [
        {"role": "user", "content": message.text},
        {"role": "assistant", "content": response}
    ]

    # Отправляем ответ пользователю
    await message.answer(response)