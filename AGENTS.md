# Repository Guidelines

## Project Structure & Module Organization

This repository is organized as chapter-based learning material for the Hello Agents course. Top-level folders group the course progression:

- `part1-foundation/`, `part2-building/`, `part3-advanced/`, and `part4-cases/` contain chapter notes and exercises.
- `capstone/chapter16/` is reserved for the final multi-agent project.
- Each chapter should keep written material in `notes.md` and runnable examples in an optional `code/` directory.
- The current runnable sample lives in `part1-foundation/chapter01/code/`, with `index.py` as the entry point, agent orchestration in `agent.py`, API configuration in `config.py`, and tool functions in `tools/`.

## Build, Test, and Development Commands

There is no project-wide build system yet. Run chapter examples from their own `code/` directory:

```powershell
cd part1-foundation\chapter01\code
python index.py
```

Install runtime dependencies in your active virtual environment before running examples that use APIs:

```powershell
python -m pip install openai requests tavily-python
```

Use `.env.example` as the template for local configuration, then create a private `.env` at the repository root. Required keys for the current sample include `DEEPSEEK_API_KEY`, `DEEPSEEK_BASE_URL`, `DEEPSEEK_MODEL_ID`, and `TAVILY_API_KEY`.

## Coding Style & Naming Conventions

Use Python 3.10+ and follow PEP 8 conventions: 4-space indentation, `snake_case` for functions and variables, and `PascalCase` for classes. Keep chapter examples small and readable. Prefer clear module boundaries, such as placing reusable external actions under `tools/` and keeping entry-point code in `index.py`.

Do not commit generated files such as `__pycache__/`, local virtual environments, or private `.env` files.

## Testing Guidelines

No automated test suite is currently present. When adding tests, use `pytest`, place tests near the relevant chapter code or under a chapter-level `tests/` directory, and name files `test_*.py`. For API-dependent code, mock network calls and keep real credentials out of tests. Run tests with:

```powershell
python -m pytest
```

## Commit & Pull Request Guidelines

Existing history uses short Conventional Commit-style subjects, such as `feat: add llm client`. Continue using concise subjects in the form `type: summary`, for example `docs: update chapter notes` or `fix: handle missing tavily key`.

Pull requests should describe the changed chapter or exercise, list any commands run, mention required environment variables, and include screenshots or terminal output when behavior changes. Link related issues or course tasks when applicable.

## Security & Configuration Tips

Keep API keys only in `.env`; never hard-code secrets in notes or code. Prefer `.env.example` for documenting required variables, and verify new examples fail clearly when configuration is missing.
