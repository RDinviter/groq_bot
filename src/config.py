import os
from dotenv import load_dotenv

# Загружаем переменные из файла .env
load_dotenv()

# Получаем токены из переменных окружения
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Проверка: если ключей нет, программа сразу об этом скажет
if not TELEGRAM_BOT_TOKEN or not GROQ_API_KEY:
    raise ValueError("❌ Не найдены API ключи! Проверь файл .env")