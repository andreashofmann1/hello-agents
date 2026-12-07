"""Command-line entry point for the ``hello`` command."""

import argparse
from collections.abc import Sequence

from hello import DEFAULT_LANG, GREETINGS, greet, shout


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="hello", description="Print a greeting.")
    parser.add_argument("--name", default="World", help="who to greet (default: World)")
    parser.add_argument(
        "--shout",
        action="store_true",
        help="shout the greeting in capitals (HELLO, WORLD!)",
    )
    parser.add_argument(
        "--lang",
        default=DEFAULT_LANG,
        choices=sorted(GREETINGS),
        help=f"language of the greeting (default: {DEFAULT_LANG})",
    )
    args = parser.parse_args(argv)
    if args.shout:
        print(shout(args.name, args.lang))
    else:
        print(greet(args.name, args.lang))
