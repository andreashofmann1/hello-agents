"""A minimal greeting package."""

__all__ = ["DEFAULT_LANG", "GREETINGS", "greet", "shout"]

DEFAULT_LANG = "en"

# "Hello" in the 20 most spoken languages, keyed by ISO 639-1 code.
GREETINGS: dict[str, str] = {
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

# English keeps its long form when shouting ("HELLO, WORLD!").
_SHOUT_OVERRIDES = {"en": "Hello"}


def _word(lang: str, table: dict[str, str]) -> str:
    try:
        return table[lang]
    except KeyError:
        supported = ", ".join(GREETINGS)
        raise ValueError(
            f"unsupported language {lang!r}; use one of: {supported}"
        ) from None


def greet(name: str = "World", lang: str = DEFAULT_LANG) -> str:
    """Return a greeting for ``name`` in the language ``lang``."""
    return f"{_word(lang, GREETINGS)}, {name}!"


def shout(name: str = "World", lang: str = DEFAULT_LANG) -> str:
    """Return the greeting for ``name`` in capitals (where the script has case)."""
    word = _word(lang, {**GREETINGS, **_SHOUT_OVERRIDES})
    return f"{word}, {name}!".upper()
