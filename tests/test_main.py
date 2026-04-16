from typer.testing import CliRunner
from weather_fit.main import app

runner = CliRunner()

def test_cli_help():
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert result.exit_code == 0
