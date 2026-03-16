import asyncio
import logging
from src.bot import dp, bot
from src.config import PROXY_URL

logging.basicConfig(level=logging.INFO)

async def main():
    """Запуск бота"""
    print(f"🔌 Прокси: {PROXY_URL or 'не указан'}")
    print("🚀 Бот запускается...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("🛑 Бот остановлен пользователем")
    except Exception as e:
        print(f"❌ Критическая ошибка: {e}")