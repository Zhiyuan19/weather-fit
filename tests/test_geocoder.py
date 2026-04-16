import pytest
from weather_fit.geocoder import Geocoder

@pytest.fixture
def geocoder():
    return Geocoder()

@pytest.mark.asyncio
async def test_geocode_beijing(geocoder):
    result = await geocoder.geocode("beijing")
    assert result is not None
    assert result["name"].lower() == "beijing"
    assert "latitude" in result
    assert "longitude" in result

@pytest.mark.asyncio
async def test_geocode_chinese(geocoder):
    result = await geocoder.geocode("北京")
    assert result is not None
    assert "latitude" in result

@pytest.mark.asyncio
async def test_geocode_not_found(geocoder):
    result = await geocoder.geocode("xyzabcnotacity")
    assert result is None
