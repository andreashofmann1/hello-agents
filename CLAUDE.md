# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Workflow rules

- Work on a branch; never commit to `main`.
- Use Conventional Commits for commit messages: `feat:`, `fix:`, `docs:`, `test:`, `ci:`, `chore:`.
- Before saying a task is done, run all three of these and fix any failures:
  ```sh
  uv run ruff check .
  uv run ruff format --check .
  uv run pytest
  ```
- Keep changes small, and add a test for every change in behaviour.

## Commands

The project is managed with uv; run everything through `uv run` so the project's `.venv` is used.

```sh
uv sync                                             # create .venv, install the package (editable) and the dev group
uv run hello --name Ada                             # run the CLI
uv run pytest                                       # all tests
uv run pytest tests/test_hello.py::test_cli_name    # a single test
uv run --isolated --python 3.12 pytest              # tests on the oldest supported Python
uv run ruff check                                   # lint (add --fix to apply fixes, including import sorting)
uv run ruff format                                  # format
uv run ruff format --check                          # check formatting without changing files
```

`ruff format` also formats Python code blocks in Markdown files, so `README.md` examples must be ruff-formatted too.

## Structure

- The distribution name is `hello-agents`, but the import package is `hello` (`src/hello/`). `[tool.uv.build-backend] module-name = "hello"` in `pyproject.toml` bridges the two; without it, `uv_build` looks for `src/hello_agents/` and the build fails.
- `src/hello/__init__.py` holds the library API (`greet`); `src/hello/cli.py` holds the argparse CLI. The `hello` console script points at `hello.cli:main`.
- `main(argv=None)` takes an optional argument list so tests can call `main([...])` directly and check stdout with `capsys`, rather than spawning a subprocess.
- Tests import `hello` from the editable install (uv installs the project because `[build-system]` is present), so there is no `pythonpath`/`sys.path` setup in the pytest config.

## Conventions

- Python 3.12 is the minimum (`requires-python = ">=3.12"`); ruff infers its target version from it, so don't use syntax newer than 3.12.
- pytest is configured in the native `[tool.pytest]` table (pytest 9+). Don't add a `[tool.pytest.ini_options]` table: pytest doesn't allow both at once.
- Ruff lint rules: the defaults plus `I` (import order), `UP` (pyupgrade) and `B` (bugbear), via `extend-select`.
- `.gitattributes` enforces LF line endings (`* text=auto eol=lf`) for text files, including on Windows checkouts.
- Add dev tools with `uv add --dev <pkg>` (goes into `[dependency-groups] dev`) and runtime dependencies with `uv add <pkg>`; commit `uv.lock` alongside `pyproject.toml`.
