set windows-shell := ["powershell.exe"]

fmt:
    uv run isort src
    uv run ruff format src

run:
    uv run precraft

check:
    uv run ruff check src
    uv run mypy --strict src