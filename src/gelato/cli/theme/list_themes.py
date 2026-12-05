from gelato.cli.ui.progress import console, print_header
from gelato.theme.theme_manager import ThemeManager


def list_themes() -> None:
    """List the available themes."""
    print_header("Theme list")
    themes = ThemeManager.get_available_themes()

    for theme in themes:
        console.print(
            f"  [cyan]{theme['theme_name'].title()} "
            f"{theme['theme_variant'].title()}[/] "
            f"[dim]- {theme['app_name']}[/]"
        )

    console.print(f"\n[bold]{len(themes)}[/] [dim]theme ports available[/]")
