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
