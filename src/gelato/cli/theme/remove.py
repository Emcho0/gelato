from time import perf_counter_ns

import typer
from rich.markup import escape

from gelato.cli.ui.progress import console, print_execution_time, print_header
from gelato.core.execution_time import elapsed_time
from gelato.theme.theme_manager import ThemeManager


def remove(theme_name: str, theme_variant: str, app_name: str) -> None:
    """Remove a theme from the desired application."""
    theme = escape(f"{theme_name}-{theme_variant}")
    application = escape(app_name)

    print_header("Theme removal")

    try:
        start = perf_counter_ns()
        manager = ThemeManager(theme_name, theme_variant, app_name)

        console.print(f"[dim]Removing[/] [cyan]{theme}[/] [dim]from {application}[/]")

        with console.status("Removing theme..."):
            manager.remove_theme()

        console.print(f"[green]✓[/] Removed {theme} successfully")
        print_execution_time(elapsed_time(start))

    except (OSError, ValueError, NotImplementedError) as error:
        console.print(f"[red]✗[/] {escape(str(error))}")
        raise typer.Exit(code=1) from error
