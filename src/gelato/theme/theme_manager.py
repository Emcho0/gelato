class ThemeManager:
    def __init__(self, theme_name: str, theme_variant: str, app_port: str) -> None:
        self.theme_name: str = theme_name
        self.theme_variant: str = theme_variant
        self.app_port: str = app_port

    def apply_theme(self) -> None:
        raise NotImplementedError
