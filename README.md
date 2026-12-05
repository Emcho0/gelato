# Gelato - environment manager of the future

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

- Currently none, since this is a small work-in-progress project that will grow over time.
## Project status

Currently, two modules are under development: the theming module and the package management module (which will later be split into separate `tool` and `app` namespaces).

### Currently works

- Mock installation of apps
- Visualisation of operation progress
- Adding themes to Windows Terminal
- Clear feedback during theme installation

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

To test the funcionality:

```bash
uv run gelato <command>
```
