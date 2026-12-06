import typer

from gelato.cli.theme.add import add
from gelato.cli.theme.apply import apply
from gelato.cli.theme.list_themes import list_themes
from gelato.cli.theme.remove import remove

app = typer.Typer(
    help="Manage application themes.",
    no_args_is_help=True,
)

app.command()(apply)
app.command("list")(list_themes)
app.command()(add)
app.command()(remove)
