"""Command-line entry point for the ``hello`` command."""

import argparse
from collections.abc import Sequence

from hello import greet


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="hello", description="Print a greeting.")
    parser.add_argument("--name", default="World", help="who to greet (default: World)")
    args = parser.parse_args(argv)
    print(greet(args.name))
