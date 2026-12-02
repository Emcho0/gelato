import typer

from gelato.cli.pm import app as pm
from gelato.cli.theme import app as theme

app = typer.Typer(
    help="A cross-platform package manager.",
    no_args_is_help=True,
)

app.add_typer(pm, name="pm")
app.add_typer(theme, name="theme")
