"""Weather API client using Open-Meteo Forecast API."""
import httpx


class WeatherAPI:
    """Fetch weather data from Open-Meteo Forecast API."""

    FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

    async def get_weather(
        self,
        latitude: float,
        longitude: float,
        days: int = 1,
    ) -> dict:
        """
        Fetch weather data for coordinates.

        Args:
            latitude: Latitude coordinate
            longitude: Longitude coordinate
            days: Number of forecast days (1-7)

        Returns:
            Weather data dict with current and daily forecast
        """
        async with httpx.AsyncClient() as client:
            response = await client.get(
                self.FORECAST_URL,
                params={
                    "latitude": latitude,
                    "longitude": longitude,
                    "current": [
                        "temperature_2m",
                        "relative_humidity_2m",
                        "wind_speed_10m",
                        "precipitation_probability",
                    ],
                    "daily": [
                        "temperature_2m_max",
                        "temperature_2m_min",
                        "precipitation_probability_max",
                        "wind_speed_10m_max",
                    ],
                    "timezone": "auto",
                    "forecast_days": days,
                }
            )
            response.raise_for_status()
            return response.json()
