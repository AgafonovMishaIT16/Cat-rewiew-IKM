"""
<module name="main">
    <summary>
        Точка входа приложения.
    </summary>
    <description>
        Импортирует модуль handlers (что регистрирует
        все обработчики через декораторы) и запускает
        long-polling цикл бота.
    </description>
    <usage>
        python main.py
    </usage>
</module>
"""

import handlers  # noqa: F401 — регистрирует обработчики

from config import bot

if __name__ == "__main__":
    print("Бот запущен...")
    bot.polling(non_stop=True)
