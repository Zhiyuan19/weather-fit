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


async def _run(city: str, days: int, lang: str) -> dict | None:
    """Execute the weather query and recommendation workflow."""
    # Initialize components
    geocoder = Geocoder()
    weather_api = WeatherAPI()
    recommender = OutfitRecommender()
    formatter = WeatherFormatter()

    # Step 1: Geocode city name to coordinates
    console.print(f"[cyan]正在查询 {city} 的天气...[/cyan]")
    geo_result = await geocoder.geocode(city)
    if geo_result is None:
        return None

    # Step 2: Fetch weather data
    weather_data = await weather_api.get_weather(
        latitude=geo_result["latitude"],
        longitude=geo_result["longitude"],
        days=days,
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
