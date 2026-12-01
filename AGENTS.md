# Repository Guidelines

## Project Structure & Module Organization

This repository is a small Python assistant project. `agent.py` configures the LangChain agent, its compound-interest tool, and example requests. `weather_tool.py` contains the Open-Meteo geocoding and current-weather tool. There is no dedicated test or asset directory; add tests under `tests/` if the project grows. Keep reusable tools separate from agent setup.

## Build, Test, and Development Commands

Use the project virtual environment when available. From the repository root:

- `.venv\Scripts\Activate.ps1` activates the Windows environment.
- `python agent.py` runs the sample compound-interest and Toronto-weather requests. It needs the configured Google model credentials and network access.
- `python -m py_compile agent.py weather_tool.py` checks both modules for Python syntax errors without calling external services.

No dependency manifest or build script is currently present. If adding dependencies, introduce a tracked `requirements.txt` or `pyproject.toml` and document its install command here.

## Coding Style & Naming Conventions

Follow standard Python conventions: four spaces per indentation level, `snake_case` for functions and variables, and descriptive names for tools. Keep tool docstrings clear about arguments and returned data. Use `requests` timeouts for network calls and raise or return useful errors for failed lookups. Avoid committing generated files such as `__pycache__/` and local environment files.

## Testing Guidelines

There is currently no test framework or automated test suite. For changes to calculations or weather response handling, add focused tests under `tests/` using `test_*.py` names; isolate network calls so tests do not require live API access. Run tests with `python -m unittest discover -s tests` once tests exist. At minimum, run the syntax check above after editing Python modules.

## Commit & Pull Request Guidelines

Git history is unavailable in this checkout, so no established commit format can be inferred. Use short, imperative commit subjects (for example, `Handle unknown weather cities`). Pull requests should summarize the behavior change, list validation performed, and link any related issue. Include example output when it helps reviewers understand changes to assistant responses.

## Security & Configuration

Keep API credentials in a local `.env` file and load them through environment configuration; never commit `.env` or paste secrets into logs. The weather tool calls public Open-Meteo endpoints and requires network access.
