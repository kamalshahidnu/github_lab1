from click.testing import CliRunner
from src.main import cli


def test_cli_add():
    runner = CliRunner()
    result = runner.invoke(cli, ["add", "2", "3"])
    assert result.exit_code == 0
    assert result.output.strip() == "5.0"


def test_cli_sub():
    runner = CliRunner()
    result = runner.invoke(cli, ["sub", "5", "3"])
    assert result.exit_code == 0
    assert result.output.strip() == "2.0"


def test_cli_mul():
    runner = CliRunner()
    result = runner.invoke(cli, ["mul", "4", "3"])
    assert result.exit_code == 0
    assert result.output.strip() == "12.0"


def test_cli_combo():
    runner = CliRunner()
    result = runner.invoke(cli, ["combo", "3", "2"])
    assert result.exit_code == 0
    assert result.output.strip() == "12.0"
