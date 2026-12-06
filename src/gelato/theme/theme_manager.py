import json
import os
import shutil
import tomllib
from pathlib import Path
from tempfile import NamedTemporaryFile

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

    # Resolve the Windows Terminal theme fragment path.
    # Not applicable for other terminal applications
    def _resolve_fragment_path(self) -> Path:
        return (
            Path(os.environ["LOCALAPPDATA"])
            / "Microsoft"
            / "Windows Terminal"
            / "Fragments"
            / "Gelato"
            / f"{self.theme_name}-{self.theme_variant}.json"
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

            fragment_path = self._resolve_fragment_path()
            fragment_path.parent.mkdir(parents=True, exist_ok=True)

            with fragment_path.open("w", encoding="utf-8") as file:
                json.dump({"schemes": [theme_data]}, file, indent=4)

        else:
            raise NotImplementedError(f"Theme adding is not supported for {self.app_port}")

    def apply_theme(self) -> None:
        """Apply an installed theme to the desired application."""
        if self.app_port == "wt":
            validate_os(["Windows"])

            fragment_path = self._resolve_fragment_path()

            if not fragment_path.is_file():
                raise ValueError("Theme must be added before applying it")

            with fragment_path.open("r", encoding="utf-8") as file:
                fragment = json.load(file)

            if not isinstance(fragment, dict):
                raise ValueError("Invalid theme fragment")

            schemes = fragment.get("schemes")

            if not isinstance(schemes, list) or not schemes:
                raise ValueError("Invalid theme fragment")

            if not isinstance(schemes[0], dict):
                raise ValueError("Invalid theme scheme")

            scheme_name = schemes[0].get("name")

            if not isinstance(scheme_name, str) or not scheme_name:
                raise ValueError("Invalid scheme name")

            settings_path = (
                Path(os.environ["LOCALAPPDATA"])
                / "Packages"
                / "Microsoft.WindowsTerminal_8wekyb3d8bbwe"
                / "LocalState"
                / "settings.json"
            )

            with settings_path.open("r", encoding="utf-8") as file:
                settings = json.load(file)

            if not isinstance(settings, dict):
                raise ValueError("Invalid settings format")

            profiles = settings.setdefault("profiles", {})

            if not isinstance(profiles, dict):
                raise ValueError("Invalid profiles format")

            defaults = profiles.setdefault("defaults", {})

            if not isinstance(defaults, dict):
                raise ValueError("Invalid profile defaults")

            defaults["colorScheme"] = scheme_name

            # Back up the original configuration.
            shutil.copy2(
                settings_path,
                settings_path.with_suffix(".json.bak"),
            )

            # Safely replace the configuration file.
            temp_path: Path | None = None

            try:
                with NamedTemporaryFile(
                    mode="w",
                    encoding="utf-8",
                    dir=settings_path.parent,
                    delete=False,
                ) as file:
                    temp_path = Path(file.name)
                    json.dump(settings, file, indent=4)

                temp_path.replace(settings_path)

            finally:
                if temp_path is not None:
                    temp_path.unlink(missing_ok=True)

        else:
            raise NotImplementedError(f"Theme application is not supported for {self.app_port}")

    def remove_theme(self) -> None:
        if self.app_port == "wt":
            validate_os(["Windows"])

            fragment_path = self._resolve_fragment_path()

            if not fragment_path.is_file():
                raise ValueError("Theme is not installed")

            with fragment_path.open("r", encoding="utf-8") as file:
                fragment = json.load(file)

            if not isinstance(fragment, dict):
                raise ValueError("Invalid theme fragment")

            schemes = fragment.get("schemes")

            if not isinstance(schemes, list) or not schemes:
                raise ValueError("Invalid theme fragment")

            if not isinstance(schemes[0], dict):
                raise ValueError("Invalid theme scheme")

            scheme_name = schemes[0].get("name")

            if not isinstance(scheme_name, str) or not scheme_name:
                raise ValueError("Invalid scheme name")

            settings_path = (
                Path(os.environ["LOCALAPPDATA"])
                / "Packages"
                / "Microsoft.WindowsTerminal_8wekyb3d8bbwe"
                / "LocalState"
                / "settings.json"
            )

            with settings_path.open("r", encoding="utf-8") as file:
                settings = json.load(file)

            if not isinstance(settings, dict):
                raise ValueError("Invalid settings format")

            profiles = settings.setdefault("profiles", {})

            if not isinstance(profiles, dict):
                raise ValueError("Invalid profiles format")

            defaults = profiles.setdefault("defaults", {})

            if not isinstance(defaults, dict):
                raise ValueError("Invalid profile defaults")

            # Switch to Campbell if the theme is currently in use.
            if defaults.get("colorScheme") == scheme_name:
                defaults["colorScheme"] = "Campbell"

                # Back up the original configuration.
                shutil.copy2(
                    settings_path,
                    settings_path.with_suffix(".json.bak"),
                )

                # Safely replace the configuration file.
                temp_path: Path | None = None

                try:
                    with NamedTemporaryFile(
                        mode="w",
                        encoding="utf-8",
                        dir=settings_path.parent,
                        delete=False,
                    ) as file:
                        temp_path = Path(file.name)
                        json.dump(settings, file, indent=4)

                    temp_path.replace(settings_path)

                finally:
                    if temp_path is not None:
                        temp_path.unlink(missing_ok=True)

            # Remove the installed theme fragment.
            fragment_path.unlink()

        else:
            raise NotImplementedError(f"Theme removal is not supported for {self.app_port}")

    # Load available themes from the local ports.toml registry.
    # A hosted Gelato registry will be available in the future.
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
