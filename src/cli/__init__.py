"""CLI package for todo application."""

__all__ = ["main"]


def main() -> None:
    """Entry point for the CLI application."""
    from src.cli.app import main as _main

    _main()
