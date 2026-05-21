"""
<module name="config">
    <summary>
        Конфигурация Telegram-бота.
    </summary>
    <description>
        Загружает переменные окружения из .env файла,
        валидирует наличие обязательных токенов
        и создаёт единственный экземпляр бота.
    </description>
    <envvars>
        <var name="TELEGRAM_BOT_TOKEN">
            Токен Telegram-бота, полученный от BotFather.
        </var>
        <var name="WEATHER_API_KEY">
            API-ключ сервиса weatherapi.com.
        </var>
    </envvars>
    <exports>
        <export name="bot" type="telebot.TeleBot">
            Экземпляр Telegram-бота.
        </export>
        <export name="WEATHER_API_KEY" type="str">
            API-ключ погодного сервиса.
        </export>
    </exports>
    <raises>
        <exception type="ValueError">
            Если TELEGRAM_BOT_TOKEN или WEATHER_API_KEY
            отсутствуют в окружении.
        </exception>
    </raises>
</module>
"""

import os

import telebot
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

if not TOKEN or not WEATHER_API_KEY:
    raise ValueError("Токены не найдены")

bot = telebot.TeleBot(TOKEN)
