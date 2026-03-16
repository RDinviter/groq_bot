import os
from dotenv import load_dotenv

# Загружаем переменные из .env
load_dotenv()

# Получаем настройки
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
PROXY_URL = os.getenv("PROXY_URL")  # Прокси для обхода блокировок

# Проверка на наличие обязательных ключей
if not TELEGRAM_BOT_TOKEN or not GROQ_API_KEY:
    raise ValueError("❌ Не найдены API ключи! Проверь файл .env")