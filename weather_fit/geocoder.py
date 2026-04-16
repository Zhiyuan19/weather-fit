"""City geocoding using Open-Meteo Geocoding API."""
import httpx


class Geocoder:
    """Convert city name to coordinates using Open-Meteo Geocoding API."""

    GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"

    async def geocode(self, city_name: str) -> dict | None:
        """
        Convert city name to coordinates.

        Args:
            city_name: City name in pinyin or Chinese

        Returns:
            Dict with 'name', 'latitude', 'longitude', or None if not found
        """
        async with httpx.AsyncClient() as client:
            response = await client.get(
                self.GEOCODING_URL,
                params={
                    "name": city_name,
                    "count": 1,
                    "language": "zh" if self._is_chinese(city_name) else "en",
                }
            )
            response.raise_for_status()
            data = response.json()

            results = data.get("results")
            if not results:
                return None

            return {
                "name": results[0]["name"],
                "latitude": results[0]["latitude"],
                "longitude": results[0]["longitude"],
            }

    @staticmethod
    def _is_chinese(text: str) -> bool:
        """Check if text contains Chinese characters."""
        return any("\u4e00" <= char <= "\u9fff" for char in text)
