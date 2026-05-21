"""
<module name="handlers">
    <summary>
        Обработчики сообщений Telegram-бота.
    </summary>
    <description>
        Регистрирует все message_handler-ы через декораторы
        при импорте модуля. Содержит обработчики команд,
        выбора города, действий (справка, фото, погода),
        пользовательских фото и неизвестных сообщений.
    </description>
    <dependencies>
        <dependency module="config">
            Экземпляр бота и API-ключ погоды.
        </dependency>
        <dependency module="data">
            Словарь городов и шаблоны ответов.
        </dependency>
        <dependency module="keyboards">
            Фабрики клавиатур.
        </dependency>
        <dependency module="utils">
            Управление состоянием и вспомогательные функции.
        </dependency>
    </dependencies>
</module>
"""

import random

import requests

from config import WEATHER_API_KEY, bot
from data import cities, photo_replies
from keyboards import create_cities_keyboard, create_city_menu
from utils import (
    get_city_from_user,
    normalize_city_name,
    send_error_message,
    set_city_for_user,
)

NO_CITY_MSG = "⚠️ Сначала выберите город из списка:"


# ================== КОМАНДЫ ==================


@bot.message_handler(commands=["start"])
def start(message):
    """
    <handler name="start" trigger="/start">
        <summary>
            Приветствует пользователя и показывает
            клавиатуру выбора города.
        </summary>
        <param name="message" type="telebot.types.Message">
            Входящее сообщение Telegram.
        </param>
    </handler>
    """
    bot.send_message(
        message.chat.id,
        f"Привет, {message.from_user.first_name}! 👋\n"
        "Я — Информер путешественника 🌍\n"
        "Напиши /help чтобы увидеть список городов",
        reply_markup=create_cities_keyboard(),
    )


@bot.message_handler(commands=["help"])
def help_cmd(message):
    """
    <handler name="help_cmd" trigger="/help">
        <summary>
            Выводит список доступных городов.
        </summary>
        <param name="message" type="telebot.types.Message">
            Входящее сообщение Telegram.
        </param>
    </handler>
    """
    city_list = "\n".join(cities.keys())
    bot.send_message(
        message.chat.id,
        f"Доступные города:\n{city_list}\n\n"
        "Выберите город из меню ниже или введите название:",
        reply_markup=create_cities_keyboard(),
    )


@bot.message_handler(commands=["bye"])
def bye(message):
    """
    <handler name="bye" trigger="/bye">
        <summary>Отправляет прощальное сообщение.</summary>
        <param name="message" type="telebot.types.Message">
            Входящее сообщение Telegram.
        </param>
    </handler>
    """
    bot.send_message(message.chat.id, "До свидания! ✈️")


# ================== ВЫБОР ГОРОДА ==================


def _is_city_change(message):
    """
    <method name="_is_city_change">
        <summary>
            Фильтр: нажата кнопка «Выбрать другой город».
        </summary>
        <param name="message" type="telebot.types.Message">
            Входящее сообщение Telegram.
        </param>
        <returns type="bool">
            True, если текст совпадает с кнопкой.
        </returns>
    </method>
    """
    return message.text == "Выбрать другой город"


@bot.message_handler(func=_is_city_change)
def change_city(message):
    """
    <handler name="change_city"
             trigger="Кнопка «Выбрать другой город»">
        <summary>
            Возвращает пользователя к выбору города.
        </summary>
        <param name="message" type="telebot.types.Message">
            Входящее сообщение Telegram.
        </param>
    </handler>
    """
    bot.send_message(
        message.chat.id,
        "Выберите город:",
        reply_markup=create_cities_keyboard(),
    )


def _is_known_city(message):
    """
    <method name="_is_known_city">
        <summary>
            Фильтр: текст сообщения — известный город.
        </summary>
        <param name="message" type="telebot.types.Message">
            Входящее сообщение Telegram.
        </param>
        <returns type="bool">
            True, если город найден в словаре cities.
        </returns>
    </method>
    """
    return (
        message.text in cities
        or normalize_city_name(message.text) is not None
    )


@bot.message_handler(func=_is_known_city)
def city_menu(message):
    """
    <handler name="city_menu"
             trigger="Название города из списка">
        <summary>
            Сохраняет выбранный город и показывает меню
            действий.
        </summary>
        <param name="message" type="telebot.types.Message">
            Входящее сообщение Telegram.
        </param>
    </handler>
    """
    city = (
        message.text
        if message.text in cities
        else normalize_city_name(message.text)
    )
    set_city_for_user(message.chat.id, city)
    bot.send_message(
        message.chat.id,
        f"✅ Выбран город: {city}\n\nВыберите действие:",
        reply_markup=create_city_menu(),
    )


# ================== СПРАВКА ==================


@bot.message_handler(func=lambda m: m.text == "Справка")
def info(message):
    """
    <handler name="info" trigger="Кнопка «Справка»">
        <summary>
            Выводит справочную информацию о выбранном
            городе: страна, координаты, площадь, население.
        </summary>
        <param name="message" type="telebot.types.Message">
            Входящее сообщение Telegram.
        </param>
        <remarks>
            Если город не выбран, перенаправляет к /help.
        </remarks>
    </handler>
    """
    city = get_city_from_user(message.chat.id)
    if not city:
        send_error_message(message.chat.id, NO_CITY_MSG)
        help_cmd(message)
        return

    c = cities[city]
    text = (
        f"🏙 {city}\n"
        f"🌍 Страна: {c['country']}\n"
        f"📍 Широта: {c['lat']}\n"
        f"📍 Долгота: {c['lon']}\n"
        f"📐 Площадь: {c['area']}\n"
        f"👥 Население: {c['population']}"
    )
    bot.send_message(message.chat.id, text)


# ================== ФОТО ==================


@bot.message_handler(func=lambda m: m.text == "Фото")
def send_photos(message):
    """
    <handler name="send_photos" trigger="Кнопка «Фото»">
        <summary>
            Отправляет фотографии выбранного города.
        </summary>
        <description>
            Пытается отправить фото по URL напрямую.
            При неудаче скачивает содержимое через
            requests и отправляет как байты.
        </description>
        <param name="message" type="telebot.types.Message">
            Входящее сообщение Telegram.
        </param>
        <remarks>
            Если город не выбран, перенаправляет к /help.
            Если ни одно фото не загрузилось — сообщает
            об ошибке.
        </remarks>
    </handler>
    """
    city = get_city_from_user(message.chat.id)
    if not city:
        send_error_message(message.chat.id, NO_CITY_MSG)
        help_cmd(message)
        return

    bot.send_message(message.chat.id, "📸 Загружаю фотографии...")

    success_count = 0
    for url in cities[city]["photos"]:
        caption = f"🌆 {city}\n🔗 {url}"
        try:
            bot.send_photo(
                message.chat.id, url, caption=caption,
            )
            success_count += 1
        except Exception:
            try:
                resp = requests.get(url, timeout=10)
                if resp.status_code == 200:
                    bot.send_photo(
                        message.chat.id,
                        resp.content,
                        caption=caption,
                    )
                    success_count += 1
            except Exception:
                pass

    if success_count == 0:
        send_error_message(
            message.chat.id,
            "⚠️ Не удалось загрузить фотографии. "
            "Попробуйте позже.",
        )


# ================== ПОГОДА ==================


@bot.message_handler(func=lambda m: m.text == "Погода")
def weather(message):
    """
    <handler name="weather" trigger="Кнопка «Погода»">
        <summary>
            Запрашивает и выводит текущую погоду
            для выбранного города.
        </summary>
        <description>
            Использует WeatherAPI (weatherapi.com).
            Показывает температуру в °C и °F,
            местное время и описание погоды.
        </description>
        <param name="message" type="telebot.types.Message">
            Входящее сообщение Telegram.
        </param>
        <remarks>
            Если город не выбран, перенаправляет к /help.
        </remarks>
        <exceptions>
            <exception type="RequestException">
                Нет соединения с сервисом.
            </exception>
            <exception type="ValueError">
                API вернул ошибку.
            </exception>
        </exceptions>
    </handler>
    """
    city = get_city_from_user(message.chat.id)
    if not city:
        send_error_message(message.chat.id, NO_CITY_MSG)
        help_cmd(message)
        return

    url = (
        "https://api.weatherapi.com/v1/current.json"
        f"?key={WEATHER_API_KEY}&q={city}&lang=ru"
    )

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        if "error" in data:
            raise ValueError("Ошибка API")

        temp_c = data["current"]["temp_c"]
        temp_f = data["current"]["temp_f"]
        local_time = data["location"]["localtime"]
        condition = data["current"]["condition"]["text"]

        bot.send_message(
            message.chat.id,
            f"🌤 Погода в {city}\n"
            f"🕒 {local_time}\n"
            f"🌡 {temp_c}°C / {temp_f}°F\n"
            f"☁️ {condition}",
        )

    except requests.exceptions.RequestException:
        send_error_message(
            message.chat.id,
            "⚠️ Нет соединения с сервисом погоды.",
        )
    except ValueError:
        send_error_message(
            message.chat.id,
            "⚠️ Ошибка получения данных о погоде.",
        )
    except Exception:
        send_error_message(
            message.chat.id, "⚠️ Неизвестная ошибка.",
        )


# ================== ФОТО ОТ ПОЛЬЗОВАТЕЛЯ ==================


@bot.message_handler(content_types=["photo"])
def reply_photo(message):
    """
    <handler name="reply_photo"
             trigger="Пользователь отправил фото">
        <summary>
            Отвечает случайными фразами на фото
            пользователя.
        </summary>
        <description>
            Выбирает 3 случайные фразы из photo_replies
            и отправляет их одним сообщением.
        </description>
        <param name="message" type="telebot.types.Message">
            Входящее сообщение Telegram с фото.
        </param>
    </handler>
    """
    replies = random.sample(photo_replies, k=3)
    text = "\n".join(replies)
    bot.send_message(message.chat.id, text)


# ================== НЕИЗВЕСТНЫЕ СООБЩЕНИЯ ==================


@bot.message_handler(func=lambda m: True)
def handle_unknown(message):
    """
    <handler name="handle_unknown" trigger="Любой текст">
        <summary>
            Обрабатывает все нераспознанные сообщения.
        </summary>
        <description>
            Пытается распознать название города.
            Если успешно — перенаправляет в city_menu.
            Иначе — сообщает, что город не найден.
        </description>
        <param name="message" type="telebot.types.Message">
            Входящее сообщение Telegram.
        </param>
    </handler>
    """
    city = normalize_city_name(message.text)

    if city:
        city_menu(message)
    else:
        bot.send_message(
            message.chat.id,
            f"❌ Город '{message.text}' не найден.\n\n"
            "Выберите город из списка ниже "
            "или введите название правильно:",
            reply_markup=create_cities_keyboard(),
        )
