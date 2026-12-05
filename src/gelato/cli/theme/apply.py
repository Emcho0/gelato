from rich.markup import escape

from gelato.cli.ui.progress import console, print_header, simulate_progress


def apply(theme_name: str, theme_variant: str, app_name: str) -> None:
    """Apply a theme to an application."""
    theme = escape(f"{theme_name}-{theme_variant}")
    application = escape(app_name)

    print_header("Theme application")

    console.print(f"[dim]Applying[/] [cyan]{theme}[/] [dim]to {application}[/]")

    simulate_progress(
        [
            ("Resolving", 0.5),
            ("Fetching", 1.0),
            ("Preparing", 0.5),
            ("Applying", 1.0),
        ]
    )

    console.print(f"[green]✓[/] Applied {theme} for {application} successfully")
