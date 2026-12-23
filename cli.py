"""CLI tool starter — click-based command pattern."""
import argparse
import json
import sys


def cmd_hello(args: argparse.Namespace) -> None:
    print(f"Hello, {args.name}!")


def cmd_json(args: argparse.Namespace) -> None:
    data = {"status": "ok", "message": "hello"}
    print(json.dumps(data, indent=2))


def cmd_count(args: argparse.Namespace) -> None:
    print(f"Count: {args.count}")


def main() -> None:
    parser = argparse.ArgumentParser(description="CLI tool starter")
    sub = parser.add_subparsers(dest="command", required=True)

    p_hello = sub.add_parser("hello", help="Say hello")
    p_hello.add_argument("--name", default="World")
    p_hello.set_defaults(func=cmd_hello)

    p_json = sub.add_parser("json", help="Print JSON")
    p_json.set_defaults(func=cmd_json)

    p_count = sub.add_parser("count", help="Print count")
    p_count.add_argument("--count", type=int, default=0)
    p_count.set_defaults(func=cmd_count)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
