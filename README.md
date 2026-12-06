# Gelato - environment manager of the future
> [!WARNING]
> This repository is archived due to the maintenance complexity of the planned Python and Rust hybrid architecture.
>
> Gelato served as a functional Python prototype. Development will continue under **Lutma**, a fully Rust-based implementation focused on performance, maintainability and simpler distribution.
>
> The project is also being renamed to avoid naming conflicts with [usegelato/gelato](https://github.com/usegelato/gelato).
>
> The original vision remains unchanged.
## What is Gelato?

Gelato is not your typical manager. It aims to install apps (locally or globally) and manage themes for your apps (select apps only, not every app is supported).

## Why Gelato?

There are tools that can do the same things as Gelato, but separately. You need to install a package manager first to add apps and development tools. Then, if you want to apply a theme, you either have to install it manually or use a specialised theme manager, which requires additional effort.

## Project philosophy
**It is just that simple:**
Extend `gelato` your way - no need to install separate tools when the same functionality can be provided through Gelato's modules.

## Project goals

- Reduce the redundancy of installing multiple tools to achieve the same result as Gelato.
- Provide a high-quality user experience.

## Project anti-goals

Not yet formally defined, as Gelato is still in its early stages of development.

## Project status

Currently, two modules are under development: the theming module and the package management module (which will later be split into separate `tool` and `app` namespaces).

### Currently works

- Mock installation of apps
- Visualisation of operation progress
- Adding themes to Windows Terminal
- Clear feedback during theme installation
- Theme application and removal
- Automatic fallback to Campbell when removing the active default theme
- Configuration backups before modifications
- Adaptive execution time display

### Planned

- Rust integration for parts that require more systems-level logic
- Support for community modules
- Removable modules
- GUI support for easier access (it will include app ratings, user reviews and so much more)

### Not planned
- Adding complex modules that don't fit within the scope of this project

## Installation and usage

Installation and usage instructions will be available once the modules work as intended, rather than relying on mock implementations.

## Development

Requirements:
- uv (tested with version 0.13.10)

To test the functionality:

```bash
uv run gelato <command>
```

To install Gelato locally in editable mode:

```bash
uv tool install --editable .
gelato <command>
```

To uninstall the editable installation:

```bash
uv tool uninstall gelato
```
