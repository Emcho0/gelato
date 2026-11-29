import typer

from gelato.cli.add import add
from gelato.cli.apply import apply

app = typer.Typer(
    help="A cross-platform package manager.",
    no_args_is_help=True,
)

app.command()(add)
app.command()(apply)
