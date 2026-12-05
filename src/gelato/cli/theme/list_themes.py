from time import perf_counter_ns

from gelato.cli.ui.progress import console, print_execution_time, print_header
from gelato.core.execution_time import elapsed_time
from gelato.theme.theme_manager import ThemeManager


def list_themes() -> None:
    """List the available themes."""
    print_header("Theme list")

    start = perf_counter_ns()
    themes = ThemeManager.get_available_themes()

    for theme in themes:
        console.print(
            f"{theme['theme_name'].title()} {theme['theme_variant'].title()} - {theme['app_name']}"
        )

    console.print(f"{len(themes)} [dim]currently available[/]")

    print_execution_time(elapsed_time(start))
