from groq import Groq
from src.config import GROQ_API_KEY

# Создаем клиент Groq
client = Groq(api_key=GROQ_API_KEY)

async def get_groq_response(user_message: str, history: list = None) -> str:
    """
    Отправляет запрос в Groq и возвращает ответ.
    :param user_message: Сообщение от пользователя
    :param history: История переписки (для контекста)
    """
    # Формируем список сообщений для API
    messages = history or []
    messages.append({"role": "user", "content": user_message})

    try:
        # Делаем запрос к API
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",  # Быстрая и дешевая модель
            messages=messages,
            temperature=0.7,  # Креативность (0 - точно, 1 - креативно)
            max_tokens=1024,
        )
        return completion.choices[0].message.content
    except Exception as e:
        return f"⚠️ Ошибка Groq: {str(e)}"