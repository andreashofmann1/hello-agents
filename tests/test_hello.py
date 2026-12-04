import pytest

from hello import greet
from hello.cli import main


def test_greet_default() -> None:
    assert greet() == "Hello, World!"


def test_greet_name() -> None:
    assert greet("Ada") == "Hello, Ada!"


def test_cli_default(capsys: pytest.CaptureFixture[str]) -> None:
    main([])
    assert capsys.readouterr().out == "Hello, World!\n"


def test_cli_name(capsys: pytest.CaptureFixture[str]) -> None:
    main(["--name", "Ada"])
    assert capsys.readouterr().out == "Hello, Ada!\n"
