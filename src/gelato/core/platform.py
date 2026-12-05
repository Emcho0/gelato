import platform


def validate_os(supported_os: list[str]) -> None:
    current_os = platform.system()

    if current_os not in supported_os:
        raise OSError(
            f"Unsupported operating system: {current_os}. Supported: {', '.join(supported_os)}."
        )
