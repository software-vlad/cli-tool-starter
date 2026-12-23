# cli-tool-starter

Professional Python CLI starter built on `argparse`. Greet users, emit JSON, print counts, and run quick arithmetic — all from one tiny, dependency-free file.

![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![argparse](https://img.shields.io/badge/stdlib-argparse-green.svg)
![pytest](https://img.shields.io/badge/tested%20with-pytest-0A9ED9.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-yellow.svg)

## One-line pitch

A minimal, extensible Python command-line toolkit with subcommands, verbose diagnostics, and full pytest coverage — ready to fork and ship.

## Features

- **`hello`** — personalized greeting (`--name`)
- **`json`** — pretty-printed JSON payload
- **`count`** — print a numeric count (`--count`)
- **`calc`** — `add` or `subtract` a list of numbers
- **`--verbose`** — diagnostic trace on every subcommand
- Zero third-party dependencies; stdlib `argparse` only
- pytest suite with `capsys` capture assertions

## Command table

| Command | Example | Output |
|---------|---------|--------|
| `hello` | `python cli.py hello --name Keith` | `Hello, Keith!` |
| `json` | `python cli.py json` | `{"status": "ok", "message": "hello"}` |
| `count` | `python cli.py count --count 42` | `Count: 42` |
| `calc` | `python cli.py calc add 1 2 3` | `add: 6` |
| `calc` | `python cli.py calc subtract 10 2 1` | `subtract: 7` |

Append `--verbose` to any subcommand for diagnostic output:

```
python cli.py hello --name Keith --verbose
# [verbose] target name: 'Keith'
# Hello, Keith!
```

## Quick start

```bash
git clone https://github.com/software-vlad/cli-tool-starter.git
cd cli-tool-starter

# Run it
python cli.py hello --name Keith
python cli.py json
python cli.py count --count 42
python cli.py calc add 1 2 3
python cli.py calc subtract 10 2 1

# Run the test suite
python -m pytest
```

## Keywords

cli, command-line, python, argparse, starter template, calc, subcommand, pytest, toolkit
