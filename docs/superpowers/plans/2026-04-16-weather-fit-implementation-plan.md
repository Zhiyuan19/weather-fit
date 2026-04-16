# Weather Outfit Assistant CLI - Implementation Plan

> **For Hermes:** Use subagent-driven-development skill to implement this plan task-by-task.

**Goal:** Build a CLI tool that queries city weather from Open-Meteo API and recommends outfit suggestions

**Architecture:** A Python CLI tool using Typer framework. City name is geocoded to coordinates via Open-Meteo Geocoding API, then weather data is fetched via Open-Meteo Forecast API. A rule-based recommendation engine generates outfit suggestions based on temperature, humidity, wind speed, and precipitation probability. Output is formatted with rich terminal formatting.

**Tech Stack:** Python 3.10+ / Typer / httpx / Open-Meteo API

---

## Task 1: Initialize Project Structure

**Objective:** Create the project directory structure and initialize git repository

**Files:**
- Create: `/home/openclaw/weather-fit/pyproject.toml`
- Create: `/home/openclaw/weather-fit/README.md`
- Create: `/home/openclaw/weather-fit/LICENSE`
- Create: `/home/openclaw/weather-fit/weather_fit/__init__.py`

**Step 1: Create directory structure**

Run:
```bash
mkdir -p /home/openclaw/weather-fit/weather_fit
mkdir -p /home/openclaw/weather-fit/tests
mkdir -p /home/openclaw/weather-fit/docs/superpowers/plans
```

**Step 2: Create pyproject.toml**

```toml
[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"

[project]
name = "weather-fit"
version = "0.1.0"
description = "Weather outfit assistant CLI tool"
requires-python = ">=3.10"
dependencies = [
    "typer>=0.12.0",
    "httpx>=0.27.0",
    "rich>=13.0.0",
]

[project.scripts]
weather-fit = "weather_fit.main:app"

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
```

**Step 3: Create __init__.py**

```python
"""Weather Fit - Weather outfit assistant CLI."""
__version__ = "0.1.0"
```

**Step 4: Initialize git and commit**

Run:
```bash
cd /home/openclaw/weather-fit && git init && git add -A && git commit -m "feat: initialize project structure"
```

---

## Task 2: Create CLI Entry Point (main.py)

**Objective:** Set up Typer CLI application with basic command structure

**Files:**
- Create: `/home/openclaw/weather-fit/weather_fit/main.py`
- Create: `/home/openclaw/weather-fit/tests/test_main.py`

**Step 1: Write failing test**

```python
# tests/test_main.py
from typer.testing import CliRunner
from weather_fit.main import app

runner = CliRunner()

def test_cli_help():
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "weather-fit" in result.stdout.lower()
```

**Step 2: Run test to verify failure**

Run: `cd /home/openclaw/weather-fit && python -m pytest tests/test_main.py::test_cli_help -v`
Expected: FAIL — "ModuleNotFoundError: No module named 'weather_fit'"

**Step 3: Write minimal implementation**

```python
# weather_fit/main.py
import typer

app = typer.Typer(
    name="weather-fit",
    help="Weather outfit assistant CLI - 查询城市天气并推荐穿搭"
)

@app.command()
def main(
    city: str = typer.Argument(..., help="城市名称（拼音或中文）"),
    days: int = typer.Option(1, "--days", "-d", help="预报天数（1-7）"),
    lang: str = typer.Option("zh", "--lang", "-l", help="语言（zh/en）"),
):
    """查询城市天气并推荐穿搭"""
    typer.echo(f"正在查询 {city} 的天气...")
```

**Step 4: Install package in development mode**

Run: `cd /home/openclaw/weather-fit && pip install -e .`
Expected: Install completes without error

**Step 5: Run test to verify pass**

Run: `cd /home/openclaw/weather-fit && python -m pytest tests/test_main.py::test_cli_help -v`
Expected: PASS

**Step 6: Commit**

Run:
```bash
cd /home/openclaw/weather-fit && git add weather_fit/main.py tests/test_main.py pyproject.toml && git commit -m "feat: add CLI entry point with Typer"
```

---

## Task 3: Create Geocoder Module

**Objective:** Implement city name to coordinates conversion using Open-Meteo Geocoding API

**Files:**
- Create: `/home/openclaw/weather-fit/weather_fit/geocoder.py`
- Create: `/home/openclaw/weather-fit/tests/test_geocoder.py`

**Step 1: Write failing test**

```python
# tests/test_geocoder.py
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
```

**Step 2: Run test to verify failure**

Run: `cd /home/openclaw/weather-fit && python -m pytest tests/test_geocoder.py -v`
Expected: FAIL — "ModuleNotFoundError: No module named 'weather_fit.geocoder'"

**Step 3: Write minimal implementation**

```python
# weather_fit/geocoder.py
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
```

**Step 4: Run test to verify pass**

Run: `cd /home/openclaw/weather-fit && python -m pytest tests/test_geocoder.py -v`
Expected: PASS

**Step 5: Commit**

Run:
```bash
cd /home/openclaw/weather-fit && git add weather_fit/geocoder.py tests/test_geocoder.py && git commit -m "feat: add geocoder module for city name to coordinates"
```

---

## Task 4: Create API Client Module

**Objective:** Implement weather data fetching from Open-Meteo Forecast API

**Files:**
- Create: `/home/openclaw/weather-fit/weather_fit/api.py`
- Create: `/home/openclaw/weather-fit/tests/test_api.py`

**Step 1: Write failing test**

```python
# tests/test_api.py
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
    assert "current" in result["current"]
    assert "temperature_2m" in result["current"]
```

**Step 2: Run test to verify failure**

Run: `cd /home/openclaw/weather-fit && python -m pytest tests/test_api.py -v`
Expected: FAIL — "ModuleNotFoundError: No module named 'weather_fit.api'"

**Step 3: Write minimal implementation**

```python
# weather_fit/api.py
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
```

**Step 4: Run test to verify pass**

Run: `cd /home/openclaw/weather-fit && python -m pytest tests/test_api.py -v`
Expected: PASS

**Step 5: Commit**

Run:
```bash
cd /home/openclaw/weather-fit && git add weather_fit/api.py tests/test_api.py && git commit -m "feat: add weather API client module"
```

---

## Task 5: Create Outfit Recommender Module

**Objective:** Implement rule-based outfit recommendation engine

**Files:**
- Create: `/home/openclaw/weather-fit/weather_fit/recommender.py`
- Create: `/home/openclaw/weather-fit/tests/test_recommender.py`

**Step 1: Write failing test**

```python
# tests/test_recommender.py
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
```

**Step 2: Run test to verify failure**

Run: `cd /home/openclaw/weather-fit && python -m pytest tests/test_recommender.py -v`
Expected: FAIL — "ModuleNotFoundError: No module named 'weather_fit.recommender'"

**Step 3: Write minimal implementation**

```python
# weather_fit/recommender.py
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
```

**Step 4: Run test to verify pass**

Run: `cd /home/openclaw/weather-fit && python -m pytest tests/test_recommender.py -v`
Expected: PASS

**Step 5: Commit**

Run:
```bash
cd /home/openclaw/weather-fit && git add weather_fit/recommender.py tests/test_recommender.py && git commit -m "feat: add outfit recommendation engine"
```

---

## Task 6: Create Output Formatter Module

**Objective:** Implement formatted terminal output using Rich library

**Files:**
- Create: `/home/openclaw/weather-fit/weather_fit/formatter.py`
- Create: `/home/openclaw/weather-fit/tests/test_formatter.py`

**Step 1: Write failing test**

```python
# tests/test_formatter.py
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
    result = formatter.format(weather)
    assert "北京" in result
    assert "22" in result
    assert "8" in result
```

**Step 2: Run test to verify failure**

Run: `cd /home/openclaw/weather-fit && python -m pytest tests/test_formatter.py -v`
Expected: FAIL — "ModuleNotFoundError: No module named 'weather_fit.formatter'"

**Step 3: Write minimal implementation**

```python
# weather_fit/formatter.py
"""Output formatter for weather and outfit recommendations."""
from rich.console import Console
from rich.table import Table


class WeatherFormatter:
    """Format weather data and outfit recommendations for terminal output."""

    def __init__(self):
        self.console = Console()

    def format(self, weather: dict, outfit: dict) -> str:
        """
        Format weather and outfit data as a rich string.

        Args:
            weather: Weather data dict
            outfit: Outfit recommendation dict

        Returns:
            Formatted string representation
        """
        table = Table(
            title=f"🏙️ {weather['city']} 天气预报  {weather['date']}",
            style="bold cyan",
            show_header=True,
            header_style="bold magenta",
        )

        table.add_column("项目", style="cyan", width=15)
        table.add_column("详情", style="white")

        # Weather info
        table.add_row("🌡️ 温度", f"{weather['temp_min']}°C ~ {weather['temp_max']}°C")
        table.add_row("💧 湿度", f"{weather['humidity']}%")
        table.add_row("🌬️ 风速", f"{weather['wind_speed']} km/h")
        table.add_row("🌧️ 降水概率", f"{weather['precipitation_prob']}%")

        self.console.print(table)
        self.console.print()

        # Outfit recommendations
        outfit_table = Table(
            title="👔 今日穿搭建议",
            style="bold green",
            show_header=True,
            header_style="bold magenta",
        )
        outfit_table.add_column("时段/类型", style="cyan", width=15)
        outfit_table.add_column("建议", style="white")

        outfit_table.add_row("📅 日间", outfit["day"])
        outfit_table.add_row("🌅 早晚", outfit["morning_evening"])

        self.console.print(outfit_table)
        self.console.print()

        # Accessories
        acc_table = Table(
            title="🎒 配件建议",
            style="bold yellow",
        )
        acc_table.add_column("配件", style="yellow")
        for acc in outfit["accessories"]:
            acc_table.add_row(f"• {acc}")

        self.console.print(acc_table)
        self.console.print()

        # Notes
        notes_table = Table(
            title="💡 特殊提示",
            style="bold red",
        )
        notes_table.add_column("提示", style="red")
        for note in outfit["notes"]:
            notes_table.add_row(f"• {note}")

        self.console.print(notes_table)

        return ""
```

**Step 4: Run test to verify pass**

Run: `cd /home/openclaw/weather-fit && python -m pytest tests/test_formatter.py -v`
Expected: PASS

**Step 5: Commit**

Run:
```bash
cd /home/openclaw/weather-fit && git add weather_fit/formatter.py tests/test_formatter.py && git commit -m "feat: add output formatter module"
```

---

## Task 7: Integrate All Modules in main.py

**Objective:** Wire up all modules in the CLI entry point to create complete workflow

**Files:**
- Modify: `/home/openclaw/weather-fit/weather_fit/main.py`

**Step 1: Write failing test**

```python
# Add to tests/test_main.py
@pytest.mark.asyncio
async def test_main_workflow_integration():
    """Test full workflow with mocked API calls."""
    from unittest.mock import AsyncMock, patch
    from typer.testing import CliRunner
    from weather_fit.main import app

    runner = CliRunner()

    mock_geocode_result = {
        "name": "Beijing",
        "latitude": 39.9042,
        "longitude": 116.4074,
    }

    mock_weather_result = {
        "current": {
            "temperature_2m": 20,
            "relative_humidity_2m": 45,
            "wind_speed_10m": 12,
            "precipitation_probability": 20,
        },
        "daily": {
            "temperature_2m_max": [22],
            "temperature_2m_min": [8],
            "precipitation_probability_max": [20],
            "wind_speed_10m_max": [15],
        },
    }

    with patch("weather_fit.main.Geocoder") as MockGeocoder, \
         patch("weather_fit.main.WeatherAPI") as MockWeatherAPI:

        MockGeocoder.return_value.geocode = AsyncMock(return_value=mock_geocode_result)
        MockWeatherAPI.return_value.get_weather = AsyncMock(return_value=mock_weather_result)

        result = runner.invoke(app, ["beijing"])
        assert result.exit_code == 0
```

**Step 2: Run test to verify failure**

Run: `cd /home/openclaw/weather-fit && python -m pytest tests/test_main.py::test_main_workflow_integration -v`
Expected: FAIL — integration not yet implemented

**Step 3: Write complete implementation**

```python
# weather_fit/main.py
"""Weather Fit CLI - Weather outfit assistant."""
import asyncio
from datetime import date

import typer
from rich.console import Console

from weather_fit.api import WeatherAPI
from weather_fit.formatter import WeatherFormatter
from weather_fit.geocoder import Geocoder
from weather_fit.recommender import OutfitRecommender

app = typer.Typer(
    name="weather-fit",
    help="Weather outfit assistant CLI - 查询城市天气并推荐穿搭",
)
console = Console()


@app.command()
def main(
    city: str = typer.Argument(..., help="城市名称（拼音或中文）"),
    days: int = typer.Option(1, "--days", "-d", help="预报天数（1-7）"),
    lang: str = typer.Option("zh", "--lang", "-l", help="语言（zh/en）"),
):
    """查询城市天气并推荐穿搭"""
    try:
        result = asyncio.run(_run(city, days, lang))
        if result is None:
            console.print(f"[red]未找到城市 '{city}'，请检查拼写[/red]")
    except Exception as e:
        console.print(f"[red]错误: {str(e)}[/red]")
        raise typer.Exit(code=1)


def _run(city: str, days: int, lang: str) -> dict | None:
    """Execute the weather query and recommendation workflow."""
    # Initialize components
    geocoder = Geocoder()
    weather_api = WeatherAPI()
    recommender = OutfitRecommender()
    formatter = WeatherFormatter()

    # Step 1: Geocode city name to coordinates
    console.print(f"[cyan]正在查询 {city} 的天气...[/cyan]")
    geo_result = asyncio.run(geocoder.geocode(city))
    if geo_result is None:
        return None

    # Step 2: Fetch weather data
    weather_data = asyncio.run(
        weather_api.get_weather(
            latitude=geo_result["latitude"],
            longitude=geo_result["longitude"],
            days=days,
        )
    )

    # Step 3: Extract relevant weather info for today
    current = weather_data["current"]
    daily = weather_data["daily"]

    weather = {
        "city": geo_result["name"],
        "date": date.today().isoformat(),
        "temp_max": int(daily["temperature_2m_max"][0]),
        "temp_min": int(daily["temperature_2m_min"][0]),
        "humidity": int(current["relative_humidity_2m"]),
        "wind_speed": int(current["wind_speed_10m"]),
        "precipitation_prob": int(daily["precipitation_probability_max"][0]),
    }

    # Step 4: Generate outfit recommendation
    outfit = recommender.recommend(weather)

    # Step 5: Format and display output
    formatter.format(weather, outfit)

    return weather


if __name__ == "__main__":
    app()
```

**Step 4: Run test to verify pass**

Run: `cd /home/openclaw/weather-fit && python -m pytest tests/test_main.py -v`
Expected: PASS

**Step 5: Commit**

Run:
```bash
cd /home/openclaw/weather-fit && git add weather_fit/main.py && git commit -m "feat: integrate all modules in CLI entry point"
```

---

## Task 8: Add README and Finalize

**Objective:** Create README with usage instructions and finalize project

**Files:**
- Modify: `/home/openclaw/weather-fit/README.md`

**Step 1: Write README content**

```markdown
# weather-fit 🌦️👔

Weather outfit assistant CLI - 查询城市天气并推荐穿搭

## 功能特点

- 🌡️ 查询城市天气预报（温度、湿度、风速、降水概率）
- 👔 基于天气数据智能推荐穿搭
- 🌍 支持拼音和中文城市名
- 📅 支持 1-7 天预报
- 🎨 美观的终端输出格式

## 安装

```bash
pip install weather-fit
```

或从源码安装：

```bash
git clone https://github.com/yourusername/weather-fit.git
cd weather-fit
pip install -e .
```

## 使用方法

### 基本用法

```bash
# 拼音城市名
weather-fit beijing

# 中文城市名
weather-fit 北京

# 3天预报
weather-fit shanghai --days 3
```

### 输出示例

```
┌─────────────────────────────────────┐
│  🏙️ 北京 天气预报  2026-04-17        │
├─────────────────────────────────────┤
│  🌡️ 温度：8°C ~ 22°C                │
│  💧 湿度：45%                       │
│  🌬️ 风速：12 km/h                  │
│  🌧️ 降水概率：20%                   │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│  👔 今日穿搭建议                      │
├─────────────────────────────────────┤
│  📅 日间：轻薄长袖 + 牛仔裤            │
│  🌅 早晚：薄外套必备                  │
└─────────────────────────────────────┘
```

## 技术栈

- Python 3.10+
- [Typer](https://typer.tiangolo.com/) - CLI框架
- [httpx](https://www.python-httpx.org/) - HTTP客户端
- [Rich](https://rich.readthedocs.io/) - 终端美化
- [Open-Meteo](https://open-meteo.com/) - 免费天气API

## License

MIT
```

**Step 2: Final verification - run all tests**

Run: `cd /home/openclaw/weather-fit && python -m pytest tests/ -v`
Expected: ALL PASS

**Step 3: Test CLI manually**

Run:
```bash
cd /home/openclaw/weather-fit && weather-fit beijing
```
Expected: Weather and outfit suggestions displayed

**Step 4: Commit all changes**

Run:
```bash
cd /home/openclaw/weather-fit && git add -A && git commit -m "feat: complete weather-fit CLI tool"
```

---

## Plan Summary

| Task | Description | Files Created/Modified |
|------|-------------|----------------------|
| 1 | Project structure | pyproject.toml, README.md, LICENSE |
| 2 | CLI entry point | main.py, test_main.py |
| 3 | Geocoder module | geocoder.py, test_geocoder.py |
| 4 | Weather API client | api.py, test_api.py |
| 5 | Outfit recommender | recommender.py, test_recommender.py |
| 6 | Output formatter | formatter.py, test_formatter.py |
| 7 | Integrate modules | main.py (modified) |
| 8 | README and finalize | README.md, final tests |

---

## Verification Checklist

After all tasks complete:

- [ ] `weather-fit beijing` returns weather + outfit suggestions
- [ ] `weather-fit 北京` works with Chinese input
- [ ] `weather-fit shanghai --days 3` shows 3-day forecast
- [ ] All unit tests pass
- [ ] CLI --help displays correctly
- [ ] Error handling works for invalid cities
