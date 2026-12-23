"""CLI tool starter — argparse-based command-line toolkit.

Subcommands: hello, json, count, calc.
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Sequence


def cmd_hello(args: argparse.Namespace) -> None:
    """Print a greeting."""
    if args.verbose:
        print(f"[verbose] target name: {args.name!r}")
    print(f"Hello, {args.name}!")


def cmd_json(args: argparse.Namespace) -> None:
    """Print a small JSON payload."""
    data = {"status": "ok", "message": "hello"}
    if args.verbose:
        print(f"[verbose] emitting {len(data)} keys: {sorted(data)}")
    print(json.dumps(data, indent=2))


def cmd_count(args: argparse.Namespace) -> None:
    """Print the requested count."""
    if args.verbose:
        print(f"[verbose] count value: {args.count}")
    print(f"Count: {args.count}")


def cmd_calc(args: argparse.Namespace) -> None:
    """Add or subtract a list of numbers."""
    if args.op == "add":
        result = sum(args.numbers)
    else:  # subtract
        result = args.numbers[0] - sum(args.numbers[1:])

    if args.verbose:
        detail = " ".join(str(n) for n in args.numbers)
        print(f"[verbose] operation={args.op} operands={detail}")
    print(f"{args.op}: {result:g}")


def build_parser() -> argparse.ArgumentParser:
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument(
        "--verbose",
        action="store_true",
        default=False,
        help="show verbose diagnostic output",
    )

    parser = argparse.ArgumentParser(
        description="CLI tool starter — professional command-line toolkit.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_hello = sub.add_parser("hello", help="Say hello to someone", parents=[common])
    p_hello.add_argument("--name", default="World", help="name to greet")
    p_hello.set_defaults(func=cmd_hello)

    p_json = sub.add_parser("json", help="Print a JSON payload", parents=[common])
    p_json.set_defaults(func=cmd_json)

    p_count = sub.add_parser("count", help="Print a count value", parents=[common])
    p_count.add_argument("--count", type=int, default=0, help="count value")
    p_count.set_defaults(func=cmd_count)

    p_calc = sub.add_parser("calc", help="Add or subtract numbers", parents=[common])
    p_calc.add_argument(
        "op",
        choices=["add", "subtract"],
        help="operation to perform",
    )
    p_calc.add_argument(
        "numbers",
        type=float,
        nargs="+",
        help="numbers to operate on",
    )
    p_calc.set_defaults(func=cmd_calc)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    args.func(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
