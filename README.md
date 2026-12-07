# hello-agents

A minimal Python package, `hello`, with a `greet()` function and a `hello` command-line tool.

Requires Python 3.12 or newer and [uv](https://docs.astral.sh/uv/).

## Install

From the project folder:

```sh
uv sync
```

This creates a virtual environment in `.venv` and installs the package together with the
development tools (pytest and ruff).

## Run

```sh
uv run hello                # Hi, World!
uv run hello --name Ada     # Hi, Ada!
uv run hello --shout        # HELLO, WORLD!
uv run hello --lang es --name Ada           # Hola, Ada!
uv run hello --lang de --shout --name Ada   # HALLO, ADA!
```

From Python:

```python
from hello import greet

greet()  # "Hi, World!"
greet("Ada")  # "Hi, Ada!"
greet("Ada", lang="fr")  # "Bonjour, Ada!"
```

`--lang` accepts 20 languages: en, zh, hi, es, fr, ar, bn, pt, ru, ur, id, de, ja, tr, ko, vi,
it, ta, te, mr. It works with both the plain and `--shout` output (scripts without
capital letters are left unchanged when shouting).

## Test

```sh
uv run pytest
```

## Lint and format

```sh
uv run ruff check           # lint
uv run ruff format          # format the code
uv run ruff format --check  # check formatting without changing files
```
