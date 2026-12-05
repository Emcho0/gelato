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

    def apply_theme(self) -> None:
        raise NotImplementedError
