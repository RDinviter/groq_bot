import asyncio
from src.bot import dp, bot

async def main():
    """Запуск бота"""
    print("🚀 Бот запускается...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("🛑 Бот остановлен")