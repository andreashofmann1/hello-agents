import pytest

from hello import greet
from hello.cli import main


def test_greet_default() -> None:
    assert greet() == "Hi, World!"


def test_greet_name() -> None:
    assert greet("Ada") == "Hi, Ada!"


def test_cli_default(capsys: pytest.CaptureFixture[str]) -> None:
    main([])
    assert capsys.readouterr().out == "Hi, World!\n"


def test_cli_shout(capsys: pytest.CaptureFixture[str]) -> None:
    main(["--shout"])
    assert capsys.readouterr().out == "HELLO, WORLD!\n"


def test_cli_shout_name(capsys: pytest.CaptureFixture[str]) -> None:
    main(["--shout", "--name", "Ada"])
    assert capsys.readouterr().out == "HELLO, ADA!\n"


def test_cli_name(capsys: pytest.CaptureFixture[str]) -> None:
    main(["--name", "Ada"])
    assert capsys.readouterr().out == "Hi, Ada!\n"
