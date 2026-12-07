"""Command-line entry point for the ``hello`` command."""

import argparse
from collections.abc import Sequence

from hello import greet


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="hello", description="Print a greeting.")
    parser.add_argument("--name", default="World", help="who to greet (default: World)")
    parser.add_argument(
        "--shout",
        action="store_true",
        help="shout the greeting in capitals (HELLO, WORLD!)",
    )
    args = parser.parse_args(argv)
    if args.shout:
        print(f"HELLO, {args.name.upper()}!")
    else:
        print(greet(args.name))
