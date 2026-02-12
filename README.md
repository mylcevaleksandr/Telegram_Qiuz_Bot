# Telegram Quiz Bot

Простой Telegram-бот для проведения квизов, написанный с использованием библиотеки aiogram.

---

## Установка и запуск

### Шаг 1. Клонирование репозитория

- bash git clone https://github.com/yourusername/TelegramQuizBot.git

- cd TelegramQuizBot


### Шаг 2. Создание и активация виртуального окружения

- В Windows (cmd):

1. cmd
python -m venv venv

2. venvScriptsactivate


- В macOS/Linux:

1. bash python3 -m venv venv

2. source venv/bin/activate


### Шаг 3. Установка зависимостей

- bash pip install -r requirements.txt


### Шаг 4. Настройка токена бота

- Открой файл config.py
- Вставь токен, который получил от [BotFather](https://t.me/BotFather):
 - python
API_TOKEN = "ВАШТОКЕН_ЗДЕСЬ"


### Шаг 5. Запуск бота

- bash python bot.py


---

## Использование

1. Отправьте команду /start в Telegram, чтобы начать работу с ботом.
2. Отправьте команду /quiz или напишите "Начать игру", чтобы начать новый квиз.
3. Выбирайте варианты ответов, нажимая кнопки под вопросом.
4. После последнего вопроса бот покажет ваш результат.
5. Чтобы посмотреть последний результат в любой момент, используйте команду /stats.

---

## Ссылка на бота
[@Viktor_Inna_bot](https://t.me/Viktor_Inna_bot)

---

## Требования

- Python 3.8+
- aiogram
- nest_asyncio
- и другие зависимости из requirements.txt

---

Если возникнут вопросы или предложения — открывайте issue или пишите напрямую!

---

Удачи и приятного кодинга! 🚀
