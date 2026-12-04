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
uv run hello                # Hello, World!
uv run hello --name Ada     # Hello, Ada!
```

From Python:

```python
from hello import greet

greet()  # "Hello, World!"
greet("Ada")  # "Hello, Ada!"
```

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
