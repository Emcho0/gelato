import json
import os
import tomllib
from pathlib import Path

import requests

from gelato.core.platform import validate_os


class ThemeManager:
    def __init__(
        self,
        theme_name: str,
        theme_variant: str,
        app_port: str,
    ) -> None:
        self.theme_name: str = theme_name
        self.theme_variant: str = theme_variant
        self.app_port: str = app_port
        self.port_url: str = self._resolve_port()

    # Resolve the theme port URL from the TOML registry.
    # Currently, ports are hosted as raw files on GitHub.
    def _resolve_port(self) -> str:
        path = Path(__file__).with_name("ports.toml")

        with path.open("rb") as file:
            themes = tomllib.load(file)["themes"]

        for app_type in themes["app_types"]:
            for port in themes.get(app_type, []):
                if (
                    port["theme_name"] == self.theme_name
                    and port["theme_variant"] == self.theme_variant
                    and port["app_port"] == self.app_port
                ):
                    url = port["port_url"]

                    if not isinstance(url, str):
                        raise ValueError("Invalid port URL")

                    return url

        raise ValueError(
            f"Unsupported theme port: {self.theme_name}-{self.theme_variant} for {self.app_port}"
        )

    def fetch_theme(self) -> dict[str, object]:
        if self.app_port == "wt":
            validate_os(["Windows"])

        response = requests.get(self.port_url, timeout=10)
        response.raise_for_status()

        theme = response.json()

        if not isinstance(theme, dict):
            raise ValueError("Invalid theme format")

        return theme

    def add_theme(self, theme_data: dict[str, object]) -> None:
        if self.app_port == "wt":
            validate_os(["Windows"])
            # JSON fragments are specific to Windows Terminal (Stable edition).
            # Other terminals may require different paths and configuration formats.
            fragment_dir = (
                Path(os.environ["LOCALAPPDATA"])
                / "Microsoft"
                / "Windows Terminal"
                / "Fragments"
                / "Gelato"
            )

            fragment_dir.mkdir(parents=True, exist_ok=True)

            file_path = fragment_dir / f"{self.theme_name}-{self.theme_variant}.json"

            with file_path.open("w", encoding="utf-8") as file:
                json.dump({"schemes": [theme_data]}, file, indent=4)

        else:
            raise NotImplementedError(f"Theme adding is not supported for {self.app_port}")

    # Applying the theme is not supported, do not run this command
    def apply_theme(self) -> None:
        raise NotImplementedError

    # Load available themes from the local ports.toml registry
    # A hosted Gelato registry will be available in the future
    @staticmethod
    def get_available_themes() -> list[dict[str, str]]:
        path = Path(__file__).with_name("ports.toml")

        with path.open("rb") as file:
            themes = tomllib.load(file)["themes"]

        available_themes: list[dict[str, str]] = []

        for app_type in themes["app_types"]:
            for port in themes.get(app_type, []):
                available_themes.append(
                    {
                        "theme_name": port["theme_name"],
                        "theme_variant": port["theme_variant"],
                        "app_name": port["app_name"],
                        "app_port": port["app_port"],
                    }
                )

        return available_themes
