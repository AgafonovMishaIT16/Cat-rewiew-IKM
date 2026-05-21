"""
<module name="data">
    <summary>
        Статические данные приложения.
    </summary>
    <description>
        Содержит справочную информацию о городах
        и шаблоны текстовых ответов бота.
        Не содержит логики — только данные.
    </description>
    <exports>
        <export name="cities" type="dict[str, dict]">
            Словарь городов. Ключ — название города (str),
            значение — словарь с полями:
            <fields>
                <field name="country" type="str">
                    Название страны.
                </field>
                <field name="lat" type="float">
                    Широта (latitude) в градусах.
                </field>
                <field name="lon" type="float">
                    Долгота (longitude) в градусах.
                </field>
                <field name="area" type="str">
                    Площадь города (с единицами измерения).
                </field>
                <field name="population" type="str">
                    Население города (с единицами измерения).
                </field>
                <field name="photos" type="list[str]">
                    Список URL-адресов фотографий города.
                </field>
            </fields>
        </export>
        <export name="photo_replies" type="list[str]">
            Список фраз-реакций на фото от пользователя.
        </export>
    </exports>
</module>
"""

cities = {
    "Париж": {
        "country": "Франция",
        "lat": 48.8566,
        "lon": 2.3522,
        "area": "105 км²",
        "population": "2.1 млн",
        "photos": [
            "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4b/La_Tour_Eiffel_vue_de_la_Tour_Saint-Jacques%2C_Paris_ao%C3%BBt_2014_%282%29.jpg/800px-La_Tour_Eiffel_vue_de_la_Tour_Saint-Jacques%2C_Paris_ao%C3%BBt_2014_%282%29.jpg",  # noqa: E501
        ],
    },
    "Лондон": {
        "country": "Великобритания",
        "lat": 51.5074,
        "lon": -0.1278,
        "area": "1572 км²",
        "population": "9 млн",
        "photos": [
            "https://upload.wikimedia.org/wikipedia/commons/thumb/6/67/London_Skyline_%28125508655%29.jpeg/800px-London_Skyline_%28125508655%29.jpeg",  # noqa: E501
        ],
    },
    "Токио": {
        "country": "Япония",
        "lat": 35.6895,
        "lon": 139.6917,
        "area": "2194 км²",
        "population": "14 млн",
        "photos": [
            "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b2/Skyscrapers_of_Shinjuku_2009_January.jpg/800px-Skyscrapers_of_Shinjuku_2009_January.jpg",  # noqa: E501
        ],
    },
    "Рим": {
        "country": "Италия",
        "lat": 41.9028,
        "lon": 12.4964,
        "area": "1285 км²",
        "population": "2.8 млн",
        "photos": [
            "https://upload.wikimedia.org/wikipedia/commons/thumb/5/53/Colosseum_in_Rome%2C_Italy_-_April_2007.jpg/800px-Colosseum_in_Rome%2C_Italy_-_April_2007.jpg",  # noqa: E501
        ],
    },
    "Нью-Йорк": {
        "country": "США",
        "lat": 40.7128,
        "lon": -74.0060,
        "area": "783 км²",
        "population": "8.4 млн",
        "photos": [
            "https://upload.wikimedia.org/wikipedia/commons/thumb/7/7a/View_of_Empire_State_Building_from_Rockefeller_Center_New_York_City_dllu_%28cropped%29.jpg/800px-View_of_Empire_State_Building_from_Rockefeller_Center_New_York_City_dllu_%28cropped%29.jpg",  # noqa: E501
        ],
    },
}

photo_replies = [
    "Классное фото 📸",
    "Красиво!",
    "Интересный кадр 😎",
    "Отличное фото!",
    "Мне нравится!",
]
