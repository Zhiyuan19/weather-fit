"""Outfit recommendation engine based on weather data."""
from enum import Enum


class TemperatureZone(Enum):
    """Temperature zones for outfit recommendations."""
    HOT = "hot"          # > 28°C
    WARM = "warm"        # 20-28°C
    MILD = "mild"        # 10-20°C
    COOL = "cool"        # 0-10°C
    COLD = "cold"        # < 0°C


class WindLevel(Enum):
    """Wind speed levels."""
    CALM = "calm"        # < 10 km/h
    BREEZY = "breezy"    # 10-30 km/h
    WINDY = "windy"       # 30-50 km/h
    STRONG = "strong"    # > 50 km/h


# Temperature zone recommendations (top layer)
ZONE_RECOMMENDATIONS = {
    TemperatureZone.HOT: {
        "day": "短袖T恤 + 轻薄长裤",
        "morning_evening": "薄款长袖（早晚温差大时）",
    },
    TemperatureZone.WARM: {
        "day": "轻薄长袖衬衫 + 牛仔裤/长裤",
        "morning_evening": "薄外套（夹克/开衫）",
    },
    TemperatureZone.MILD: {
        "day": "长袖 + 薄外套/毛衣",
        "morning_evening": "厚外套必备",
    },
    TemperatureZone.COOL: {
        "day": "毛衣 + 夹克/风衣",
        "morning_evening": "保暖外套/轻羽绒服",
    },
    TemperatureZone.COLD: {
        "day": "羽绒服/厚棉服 + 保暖内衣",
        "morning_evening": "加强保暖，戴手套围巾",
    },
}


class OutfitRecommender:
    """Generate outfit recommendations based on weather conditions."""

    def recommend(self, weather: dict) -> dict:
        """
        Generate outfit recommendation from weather data.

        Args:
            weather: Dict with temp_max, temp_min, humidity,
                    wind_speed, precipitation_prob

        Returns:
            Dict with day, morning_evening, accessories, notes
        """
        temp_avg = (weather["temp_max"] + weather["temp_min"]) / 2
        zone = self._get_temp_zone(temp_avg)
        wind_level = self._get_wind_level(weather["wind_speed"])
        precip = weather["precipitation_prob"]

        recs = ZONE_RECOMMENDATIONS[zone].copy()

        # Add wind-based recommendations
        accessories = []
        notes = []

        if wind_level == WindLevel.BREEZY:
            accessories.append("防风外套/风衣")
        elif wind_level == WindLevel.WINDY:
            accessories.append("Windbreaker")
            notes.append("风较大，建议穿防风外套")
        elif wind_level == WindLevel.STRONG:
            accessories.append("Windproof jacket")
            notes.append("风力较强，非必要不外出")

        # Add rain recommendations
        if precip > 50:
            accessories.append("雨伞/雨衣")
            notes.append("降水概率高，请携带雨具")
        elif precip > 20:
            accessories.append("遮阳伞（也可防小雨）")
            notes.append("有降水可能，考虑带伞")

        # Add temperature-specific notes
        if weather["temp_max"] - weather["temp_min"] > 10:
            notes.append(f"温差较大（{weather['temp_max']}°C ~ {weather['temp_min']}°C），建议分层穿搭")

        return {
            "day": recs["day"],
            "morning_evening": recs["morning_evening"],
            "accessories": accessories if accessories else ["无特殊配件需求"],
            "notes": notes if notes else ["今日天气适宜，无特殊提示"],
        }

    @staticmethod
    def _get_temp_zone(temp_avg: float) -> TemperatureZone:
        """Determine temperature zone from average temperature."""
        if temp_avg > 28:
            return TemperatureZone.HOT
        elif temp_avg >= 20:
            return TemperatureZone.WARM
        elif temp_avg >= 10:
            return TemperatureZone.MILD
        elif temp_avg >= 0:
            return TemperatureZone.COOL
        else:
            return TemperatureZone.COLD

    @staticmethod
    def _get_wind_level(wind_speed: float) -> WindLevel:
        """Determine wind level from wind speed."""
        if wind_speed < 10:
            return WindLevel.CALM
        elif wind_speed < 30:
            return WindLevel.BREEZY
        elif wind_speed < 50:
            return WindLevel.WINDY
        else:
            return WindLevel.STRONG
