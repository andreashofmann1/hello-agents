import pytest

from hello import GREETINGS, greet, shout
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


EXPECTED = {
    "en": "Hi",
    "zh": "你好",
    "hi": "नमस्ते",
    "es": "Hola",
    "fr": "Bonjour",
    "ar": "مرحبا",
    "bn": "হ্যালো",
    "pt": "Olá",
    "ru": "Привет",
    "ur": "ہیلو",
    "id": "Halo",
    "de": "Hallo",
    "ja": "こんにちは",
    "tr": "Merhaba",
    "ko": "안녕하세요",
    "vi": "Xin chào",
    "it": "Ciao",
    "ta": "வணக்கம்",
    "te": "నమస్కారం",
    "mr": "नमस्कार",
}


def test_twenty_languages() -> None:
    assert GREETINGS == EXPECTED
    assert len(GREETINGS) == 20


@pytest.mark.parametrize("lang", EXPECTED)
def test_greet_lang(lang: str) -> None:
    assert greet("Ada", lang) == f"{EXPECTED[lang]}, Ada!"


@pytest.mark.parametrize("lang", EXPECTED)
def test_shout_lang(lang: str) -> None:
    word = "Hello" if lang == "en" else EXPECTED[lang]
    assert shout("Ada", lang) == f"{word}, Ada!".upper()


@pytest.mark.parametrize("lang", EXPECTED)
def test_cli_lang_name(lang: str, capsys: pytest.CaptureFixture[str]) -> None:
    main(["--lang", lang, "--name", "Ada"])
    assert capsys.readouterr().out == f"{EXPECTED[lang]}, Ada!\n"


@pytest.mark.parametrize("lang", EXPECTED)
def test_cli_lang_shout(lang: str, capsys: pytest.CaptureFixture[str]) -> None:
    main(["--lang", lang, "--shout", "--name", "Ada"])
    assert capsys.readouterr().out == shout("Ada", lang) + "\n"


def test_cli_lang_default_is_english(capsys: pytest.CaptureFixture[str]) -> None:
    main(["--lang", "en"])
    assert capsys.readouterr().out == "Hi, World!\n"


def test_shout_known_values() -> None:
    assert shout("Ada", "de") == "HALLO, ADA!"
    assert shout("Ada", "ja") == "こんにちは, ADA!"


def test_unsupported_lang_function() -> None:
    with pytest.raises(ValueError, match="unsupported language"):
        greet("Ada", "xx")
    with pytest.raises(ValueError, match="unsupported language"):
        shout("Ada", "xx")


def test_unsupported_lang_cli(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["--lang", "xx"])
    assert exc.value.code == 2
    assert "invalid choice" in capsys.readouterr().err
