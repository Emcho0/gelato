import time

from rich.console import Console, Group
from rich.live import Live
from rich.progress import (
    BarColumn,
    Progress,
    SpinnerColumn,
    TaskProgressColumn,
    TextColumn,
)
from rich.text import Text

console = Console()


def print_header(operation: str) -> None:
    console.print(f"[cyan]Gelato[/] [dim]- {operation}[/]")


def simulate_progress(stages: list[tuple[str, float]]) -> None:
    if not stages:
        return

    total = sum(duration for _, duration in stages)

    with Progress(
        SpinnerColumn("dots", style="cyan"),
        TextColumn("[cyan]{task.description:<12}"),
        BarColumn(
            bar_width=30,
            style="grey23",
            complete_style="cyan",
            finished_style="green",
        ),
        TaskProgressColumn(),
        refresh_per_second=30,
        transient=True,
        console=console,
    ) as progress:
        task = progress.add_task(stages[0][0], total=total)

        for description, duration in stages:
            progress.update(task, description=description)

            steps = max(1, int(duration * 30))

            for _ in range(steps):
                time.sleep(duration / steps)
                progress.advance(task, duration / steps)

        progress.update(task, completed=total)


def simulate_installation(packages: list[str]) -> None:
    if not packages:
        return

    stages = [
        ("Resolving", 0.5),
        ("Downloading", 2.0),
        ("Verifying", 0.5),
        ("Extracting", 1.0),
        ("Installing", 0.5),
    ]

    duration = sum(seconds for _, seconds in stages)

    overall = Progress(
        TextColumn("[bold]Installing[/]"),
        BarColumn(
            bar_width=30,
            style="grey23",
            complete_style="cyan",
            finished_style="green",
        ),
        TextColumn("{task.fields[done]}/{task.fields[count]} apps"),
        TaskProgressColumn(),
        console=console,
    )

    details = Progress(
        SpinnerColumn(
            "dots",
            style="cyan",
            finished_text=Text("✓", style="green"),
        ),
        TextColumn("{task.description}", style="dim", markup=False),
        TextColumn("{task.fields[stage]}", style="dim cyan"),
        console=console,
    )

    overall_task = overall.add_task(
        "Installing",
        total=duration * len(packages),
        done=0,
        count=len(packages),
    )

    tasks = [details.add_task(package, total=duration, stage="Queued") for package in packages]

    with Live(
        Group(overall, details),
        console=console,
        refresh_per_second=30,
        transient=True,
    ):
        start = time.monotonic()

        while True:
            now = time.monotonic() - start
            completed = 0.0
            done = 0

            for index, task in enumerate(tasks):
                delay = index * 0.35
                elapsed = min(duration, max(0.0, now - delay))
                completed += elapsed

                if elapsed >= duration:
                    stage = "Installed"
                    done += 1
                elif now < delay:
                    stage = "Queued"
                else:
                    remaining = elapsed
                    stage = stages[-1][0]

                    for name, seconds in stages:
                        if remaining < seconds:
                            stage = name
                            break

                        remaining -= seconds

                details.update(
                    task,
                    completed=elapsed,
                    stage=stage,
                )

            overall.update(
                overall_task,
                completed=completed,
                done=done,
            )

            if done == len(packages):
                break

            time.sleep(1 / 30)


def print_execution_time(elapsed: int) -> None:
    """Display execution time in milliseconds or seconds."""
    if elapsed < 1_000_000_000:
        duration = f"{elapsed / 1_000_000:.2f}ms"
    else:
        duration = f"{elapsed / 1_000_000_000:.2f}s"

    console.print(
        f"[dim]Completed in[/] [cyan]{duration}[/]",
        highlight=False,
    )
