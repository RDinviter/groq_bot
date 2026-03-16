import os
from groq import Groq
from src.config import GROQ_API_KEY, PROXY_URL
import httpx

# Создаём HTTP-клиент с прокси (если прокси указан)
http_client = None
if PROXY_URL:
    print(f"🔌 Используем прокси: {PROXY_URL}")
    http_client = httpx.Client(
        proxy=PROXY_URL,  # ✅ Новый параметр (без 's')
        timeout=30.0
    )

# Создаём клиент Groq с кастомным HTTP-клиентом
client = Groq(
    api_key=GROQ_API_KEY,
    http_client=http_client
)


async def get_groq_response(user_message: str, history: list = None) -> str:
    """
    Отправляет запрос в Groq и возвращает ответ.

    :param user_message: Сообщение от пользователя
    :param history: История переписки для контекста
    :return: Ответ от нейросети
    """
    # Формируем список сообщений в формате OpenAI
    messages = history or []
    messages.append({"role": "user", "content": user_message})

    try:
        # Делаем запрос к API Groq
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",  # Быстрая модель
            messages=messages,
            temperature=0.7,  # Баланс креативности и точности
            max_tokens=1024,
        )
        return completion.choices[0].message.content

    except httpx.ProxyError as e:
        return f"⚠️ Ошибка прокси: {str(e)}"
    except httpx.TimeoutException as e:
        return f"⚠️ Таймаут соединения: {str(e)}"
    except Exception as e:
        return f"⚠️ Ошибка Groq: {str(e)}"