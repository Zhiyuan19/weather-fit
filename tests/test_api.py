import pytest
from weather_fit.api import WeatherAPI


@pytest.fixture
def api():
    return WeatherAPI()


@pytest.mark.asyncio
async def test_fetch_weather(api):
    # Beijing coordinates
    result = await api.get_weather(latitude=39.9042, longitude=116.4074)
    assert result is not None
    assert "current" in result
    assert "daily" in result
    assert "temperature_2m" in result["current"]
