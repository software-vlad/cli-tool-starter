"""pytest tests for cli.py using capsys."""

import json

import cli


def test_hello_default(capsys):
    rc = cli.main(["hello"])
    out = capsys.readouterr().out
    assert rc == 0
    assert out.strip() == "Hello, World!"


def test_hello_name(capsys):
    rc = cli.main(["hello", "--name", "Keith"])
    out = capsys.readouterr().out
    assert rc == 0
    assert out.strip() == "Hello, Keith!"


def test_json(capsys):
    rc = cli.main(["json"])
    captured = capsys.readouterr()
    assert rc == 0
    data = json.loads(captured.out)
    assert data == {"status": "ok", "message": "hello"}


def test_count(capsys):
    rc = cli.main(["count", "--count", "42"])
    out = capsys.readouterr().out
    assert rc == 0
    assert out.strip() == "Count: 42"


def test_calc_add(capsys):
    rc = cli.main(["calc", "add", "1", "2", "3"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "add: 6" in out


def test_calc_subtract(capsys):
    rc = cli.main(["calc", "subtract", "10", "2", "1"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "subtract: 7" in out


def test_verbose(capsys):
    rc = cli.main(["hello", "--name", "Keith", "--verbose"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "[verbose]" in out
    assert "Hello, Keith!" in out
