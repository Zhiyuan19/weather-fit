import pytest
from weather_fit.recommender import OutfitRecommender, TemperatureZone


@pytest.fixture
def recommender():
    return OutfitRecommender()


def test_temperature_zone_hot(recommender):
    assert recommender._get_temp_zone(30) == TemperatureZone.HOT


def test_temperature_zone_warm(recommender):
    assert recommender._get_temp_zone(24) == TemperatureZone.WARM


def test_temperature_zone_mild(recommender):
    assert recommender._get_temp_zone(15) == TemperatureZone.MILD


def test_temperature_zone_cool(recommender):
    assert recommender._get_temp_zone(5) == TemperatureZone.COOL


def test_temperature_zone_cold(recommender):
    assert recommender._get_temp_zone(-5) == TemperatureZone.COLD


def test_recommend_warm_day(recommender):
    weather = {
        "temp_max": 25,
        "temp_min": 18,
        "humidity": 60,
        "wind_speed": 15,
        "precipitation_prob": 10,
    }
    result = recommender.recommend(weather)
    assert "day" in result
    assert "morning_evening" in result
    assert "accessories" in result
    assert "notes" in result
