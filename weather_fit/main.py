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
