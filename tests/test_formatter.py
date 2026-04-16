from weather_fit.formatter import WeatherFormatter


def test_format_current_weather():
    formatter = WeatherFormatter()
    weather = {
        "city": "北京",
        "date": "2026-04-17",
        "temp_max": 22,
        "temp_min": 8,
        "humidity": 45,
        "wind_speed": 12,
        "precipitation_prob": 20,
    }
    outfit = {
        "day": "轻薄长袖 + 牛仔裤",
        "morning_evening": "薄外套必备",
        "accessories": ["遮阳帽"],
        "notes": ["今日天气适宜"],
    }
    result = formatter.format(weather, outfit)
    # format() prints to console and returns empty string
    # We just verify it doesn't crash
    assert result == ""
