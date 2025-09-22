import click
from .calculator import fun1, fun2, fun3, fun4


@click.group()
def cli():
    pass


@cli.command("add")
@click.argument("x", type=float)
@click.argument("y", type=float)
def add_command(x: float, y: float) -> None:
    result = fun1(x, y)
    click.echo(str(result))


@cli.command("sub")
@click.argument("x", type=float)
@click.argument("y", type=float)
def sub_command(x: float, y: float) -> None:
    result = fun2(x, y)
    click.echo(str(result))


@cli.command("mul")
@click.argument("x", type=float)
@click.argument("y", type=float)
def mul_command(x: float, y: float) -> None:
    result = fun3(x, y)
    click.echo(str(result))


@cli.command("combo")
@click.argument("x", type=float)
@click.argument("y", type=float)
def combo_command(x: float, y: float) -> None:
    result = fun4(x, y)
    click.echo(str(result))


if __name__ == "__main__":
    cli()
