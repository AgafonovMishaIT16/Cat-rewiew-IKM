"""
<module name="keyboards">
    <summary>
        Фабрики клавиатур Telegram-бота.
    </summary>
    <description>
        Предоставляет функции для создания ReplyKeyboardMarkup,
        используемых в интерфейсе бота: меню выбора города
        и меню действий над выбранным городом.
    </description>
    <dependencies>
        <dependency module="data">
            Использует словарь cities для генерации кнопок.
        </dependency>
    </dependencies>
</module>
"""

from telebot import types

from data import cities


def create_city_menu():
    """
    <method name="create_city_menu">
        <summary>
            Создаёт клавиатуру с действиями для города.
        </summary>
        <returns type="types.ReplyKeyboardMarkup">
            Клавиатура с кнопками: Справка, Фото, Погода,
            Выбрать другой город.
        </returns>
    </method>
    """
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("Справка", "Фото", "Погода")
    markup.add("Выбрать другой город")
    return markup


def create_cities_keyboard():
    """
    <method name="create_cities_keyboard">
        <summary>
            Создаёт клавиатуру со списком городов.
        </summary>
        <description>
            Генерирует кнопки из ключей словаря cities.
            Кнопки располагаются по 2 в ряд.
        </description>
        <returns type="types.ReplyKeyboardMarkup">
            Клавиатура с кнопками для каждого города.
        </returns>
    </method>
    """
    markup = types.ReplyKeyboardMarkup(
        resize_keyboard=True, row_width=2,
    )
    for city in cities:
        markup.add(city)
    return markup
