from time import perf_counter_ns

import typer
from rich.markup import escape

from gelato.cli.ui.progress import console, print_execution_time, print_header
from gelato.core.execution_time import elapsed_time
from gelato.theme.theme_manager import ThemeManager


def add(theme_name: str, theme_variant: str, app_name: str) -> None:
    """Add a theme to the desired application."""
    theme = escape(f"{theme_name}-{theme_variant}")
    application = escape(app_name)

    print_header("Theme adding")

    try:
        start = perf_counter_ns()
        manager = ThemeManager(theme_name, theme_variant, app_name)

        console.print(f"[dim]Fetching[/] [cyan]{theme}[/] [dim]for {application}[/]")

        with console.status("Fetching theme..."):
            theme_data = manager.fetch_theme()

        console.print(f"[green]✓[/] Fetched {theme} successfully")

        with console.status("Adding theme..."):
            manager.add_theme(theme_data)

        console.print(f"[green]✓[/] Added {theme} successfully")
        console.print("[yellow]![/]  Restart Windows Terminal to load the theme.")
        print_execution_time(elapsed_time(start))
    except (OSError, ValueError, NotImplementedError) as error:
        console.print(f"[red]✗[/] {escape(str(error))}")
        raise typer.Exit(code=1) from error
