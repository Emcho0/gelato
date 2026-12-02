import typer

from gelato.cli.pm.add import add

app = typer.Typer(
    help="Manage packages.",
    no_args_is_help=True,
)

app.command()(add)
