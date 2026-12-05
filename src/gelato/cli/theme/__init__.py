import typer

from gelato.cli.theme.add import add
from gelato.cli.theme.apply import apply

app = typer.Typer(
    help="Manage application themes.",
    no_args_is_help=True,
)

app.command()(apply)
app.command()(add)
