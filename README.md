# ai-engineering-journey

[![CI](https://github.com/Gulshan07/ai-engineering-journey/actions/workflows/ci.yml/badge.svg)](https://github.com/Gulshan07/ai-engineering-journey/actions/workflows/ci.yml)

From average backend engineer to AI engineering. Code, experiments and notes — progress is tracked in [LEARNING_LOG.md](LEARNING_LOG.md).

## Stack

| Tool | Purpose |
|------|---------|
| [uv](https://docs.astral.sh/uv/) | Python, dependencies, virtualenv, lockfile |
| [ruff](https://docs.astral.sh/ruff/) | Linting + formatting |
| [mypy](https://mypy.readthedocs.io/) | Static type checking (strict) |
| [pytest](https://docs.pytest.org/) | Tests + coverage |
| [pre-commit](https://pre-commit.com/) | Runs the checks on every commit |
| GitHub Actions | Runs the same checks on every push / PR |

## Setup

```bash
# install uv once: https://docs.astral.sh/uv/getting-started/installation/
git clone https://github.com/Gulshan07/ai-engineering-journey.git
cd ai-engineering-journey
uv sync                       # creates .venv with Python 3.12 + dev tools
uv run pre-commit install     # enable the git hook
```

## Everyday commands

```bash
uv run ruff check --fix .     # lint (and auto-fix)
uv run ruff format .          # format
uv run mypy                   # type-check
uv run pytest                 # tests + coverage
uv run pre-commit run --all-files   # everything, like CI
uv add <package>              # add a runtime dependency
uv add --dev <package>        # add a dev dependency
```

## Layout

```
src/ai_engineering_journey/   # package code
tests/                        # pytest tests
LEARNING_LOG.md               # daily/weekly learning notes
.github/workflows/ci.yml      # CI
```
