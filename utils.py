"""
<module name="utils">
    <summary>
        Вспомогательные функции и хранилище состояния.
    </summary>
    <description>
        Управляет состоянием выбранного города для каждого
        пользователя (in-memory), предоставляет функции
        нормализации ввода и отправки ошибок.
    </description>
    <dependencies>
        <dependency module="config">
            Экземпляр бота для отправки сообщений.
        </dependency>
        <dependency module="data">
            Словарь cities для валидации названий.
        </dependency>
    </dependencies>
</module>
"""

from config import bot
from data import cities

# Хранит выбранный пользователем город: {chat_id: city_name}
user_city = {}


def get_city_from_user(chat_id):
    """
    <method name="get_city_from_user">
        <summary>
            Возвращает выбранный пользователем город.
        </summary>
        <param name="chat_id" type="int">
            Идентификатор чата Telegram.
        </param>
        <returns type="str | None">
            Название города или None, если не выбран.
        </returns>
    </method>
    """
    return user_city.get(chat_id)


def set_city_for_user(chat_id, city):
    """
    <method name="set_city_for_user">
        <summary>
            Сохраняет выбранный город для пользователя.
        </summary>
        <param name="chat_id" type="int">
            Идентификатор чата Telegram.
        </param>
        <param name="city" type="str">
            Название города из словаря cities.
        </param>
    </method>
    """
    user_city[chat_id] = city


def normalize_city_name(text):
    """
    <method name="normalize_city_name">
        <summary>
            Нормализует пользовательский ввод названия города.
        </summary>
        <description>
            Выполняет регистронезависимый поиск по ключам
            словаря cities. Если совпадение найдено,
            возвращает каноническое написание.
        </description>
        <param name="text" type="str">
            Текст, введённый пользователем.
        </param>
        <returns type="str | None">
            Каноническое название города или None.
        </returns>
        <example>
            normalize_city_name("париж")  -> "Париж"
            normalize_city_name("ЛОНДОН") -> "Лондон"
            normalize_city_name("Берлин") -> None
        </example>
    </method>
    """
    text_lower = text.strip().lower()
    for city_name in cities:
        if city_name.lower() == text_lower:
            return city_name
    return None


def send_error_message(chat_id, text):
    """
    <method name="send_error_message">
        <summary>
            Отправляет сообщение об ошибке пользователю.
        </summary>
        <param name="chat_id" type="int">
            Идентификатор чата Telegram.
        </param>
        <param name="text" type="str">
            Текст сообщения об ошибке.
        </param>
    </method>
    """
    bot.send_message(chat_id, text)
