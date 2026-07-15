# AGENTS.md

## Project

Python project managed with **uv**. Python 3.9 (see `.python-version`).

## Commands

```bash
uv run main.py              # run the app
uv run black .              # format
uv run pylint main.py       # lint
uv run coverage run -m pytest  # test with coverage (pytest not yet added as dep)
```

## Conventions

- Format with **black**; lint with **pylint**; coverage via **coverage.py**.
- Dev dependencies are in `[dependency-groups] dev` in `pyproject.toml`, installed by default with `uv run`.
- `.venv/` is managed by uv — do not create manually.
