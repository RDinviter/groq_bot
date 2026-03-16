from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.client.session.aiohttp import AiohttpSession
from src.config import TELEGRAM_BOT_TOKEN, PROXY_URL
from src.groq_client import get_groq_response

# Создаём сессию с прокси (если он указан)
# Aiogram сам разберётся с http/socks прокси
session = AiohttpSession(proxy=PROXY_URL) if PROXY_URL else AiohttpSession()

# Инициализация бота с кастомной сессией
bot = Bot(token=TELEGRAM_BOT_TOKEN, session=session)
dp = Dispatcher()

# Простое хранилище истории (в памяти)
user_history = {}


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    """Обработка команды /start"""
    user_id = message.from_user.id
    user_history[user_id] = []
    await message.answer(
        "👋 Привет! Я AI-бот на базе Groq.\n"
        "Задай мне любой вопрос — я отвечу! 🤖"
    )


@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    """Обработка команды /help"""
    await message.answer(
        "📚 Доступные команды:\n"
        "/start — начать общение\n"
        "/help — эта справка\n"
        "/clear — очистить историю переписки"
    )


@dp.message(Command("clear"))
async def cmd_clear(message: types.Message):
    """Очистка истории"""
    user_id = message.from_user.id
    user_history[user_id] = []
    await message.answer("🗑️ История переписки очищена!")


@dp.message()
async def handle_message(message: types.Message):
    """Обработка обычных сообщений"""
    user_id = message.from_user.id

    await bot.send_chat_action(chat_id=message.chat.id, action="typing")

    history = user_history.get(user_id, [])
    response = await get_groq_response(message.text, history)

    user_history[user_id] = history + [
        {"role": "user", "content": message.text},
        {"role": "assistant", "content": response}
    ]

    if len(response) > 4096:
        for chunk in [response[i:i + 4096] for i in range(0, len(response), 4096)]:
            await message.answer(chunk)
    else:
        await message.answer(response)