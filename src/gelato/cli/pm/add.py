from typing import Annotated

import typer
from rich.markup import escape

from gelato.cli.ui.progress import console, print_header, simulate_installation


def add(
    packages: list[str],
    global_install: Annotated[
        bool, typer.Option("--global", "-g", help="Install apps globally")
    ] = False,
) -> None:
    """Install one or more applications."""
    scope = "Global" if global_install else "Local"
    package_list = escape(", ".join(packages))

    print_header(f"{scope} installation")

    simulate_installation(packages)

    console.print(f"[green]✓[/] [dim]Added {package_list} successfully[/]")
