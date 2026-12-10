# AGENTS.md

## Public interface

The public interface is the `cat-data-tools` Typer CLI (`cat_data_tools.cli:app`, declared in `pyproject.toml` under `[project.scripts]`) and the functions re-exported from `cat_data_tools/__init__.py`; `DOCS.md` lists every command and exported function. The re-exported command functions are documented once, as commands.

## Setup

- `make install` performs an editable install with flit; `make setup` is `make clean` plus install. Python >= 3.9; runtime dependencies are numpy, pandas, typer[all] and babel.
- Docker is the CI path: `docker build --tag islasgeci/cat_data_tools:latest .`, then `docker compose run --rm islasgeci`. The service is named `islasgeci`, not `cat_data_tools`; `islasgeci_dev` builds `Dockerfile.dev` on top of the `latest` image and installs the OpenCode CLI.
- Test tooling (black, flake8, mypy, mutmut, pylint, pytest) is installed by `Dockerfile`, not declared in `pyproject.toml`; the same is true of `geci_test_tools`, which `tests/test_cli.py` imports. `make check` needs those executables on PATH. `make check` does not run pylint; only `make linter` does.
- CI (`.github/workflows/actions.yml`) runs only on pushes to `develop`, in two jobs that each build `islasgeci/cat_data_tools:latest`: one runs `make check` and `make coverage`, uploads `coverage.xml` to Codecov, force-pushes the `latest` tag, pushes the `latest` and 4-character SHA images to Docker Hub and publishes the sdist and wheel to PyPI (`skip-existing: true`); the other runs `make mutants`.

## Commands

- `make check` runs `black --check --line-length 100` (it reports instead of rewriting; `make format` rewrites) and flake8 on `cat_data_tools` and `tests`, then mypy on both; `.flake8` ignores E501 and `mypy.ini` sets `ignore_missing_imports`, so black alone enforces line length. Run it before tests.
- `make tests` runs pytest from the repo root; fixtures are addressed as `tests/data/...`, so running from another directory fails.
- `make coverage` runs pytest with `--cov` plus `coverage report`; it leaves `coverage.xml` at the root.
- `make mutants` runs mutmut; `make all` is check + coverage + mutants. The trailing `expr` gate in the Makefile always exits 1, so read `mutmut results` itself.
- `make red`, `make green`, `make refactor` run `format` then commit with emoji messages; `red` restores `tests/*.py` when pytest passes and commits them when it fails, while `green` restores `cat_data_tools/*.py` and `refactor` restores both when pytest fails, discarding uncommitted edits; on success `green` and `refactor` commit both directories.
- `make init` adds the repo as a git safe directory, sets the GECI identity, then runs setup and tests.

## Conventions

- Column names at the edges are Spanish (`Fecha`, `Esfuerzo`, `Capturas`, `Tramperos`), except `write-trap-check-log`, which writes English headers. Commands translate `Fecha`/`Date` (and, for monthly summaries, `Effort`/`Esfuerzo`, `Total_individuals`/`Capturas`) at entry and restore Spanish headers on output; keep that boundary instead of changing summary logic.
- Trap status codes: `X` = capture, `A` = active, any status starting with `R` (`R`, `RX`, `RD`) = checked; zone is the part of `ID` before the first `-`.
- `write-trap-daily-status` requires `--island Socorro|Guadalupe` (Guadalupe also deduplicates on `Trapper` because positions repeat) and a JSON config with `days_active`.
- New commands go in `cli.py` as `@app.command()` and must be added to the explicit import list in `__init__.py`; there is no wildcard import.
- Deprecating a command means both `@app.command(deprecated=True)` (help label) and a `warnings.warn(..., DeprecationWarning)` in the body (runtime notice); the last examples were removed in 2.0.0, so none remain (`git show 0479d5e^:cat_data_tools/cli.py`).
- Release steps: bump `version` in `pyproject.toml` (`__version__` comes from the installed metadata, and `tests/test_cli.py` asserts it directly), add a `CHANGELOG.md` entry, and create the `vX.Y.Z` git tag used by the changelog comparison links.

## Testing notes

- `tests/test_cli.py` drives commands with `typer.testing.CliRunner` and asserts output headers and row counts; scratch CSVs are written into `tests/` and usually removed by the same test.
- `write-trap-daily-status` fixtures are `tests/data/check_traps_log.csv` (English headers) and a Spanish-dates copy created inside the test; `tests/data/trap_daily_status_config.json` sets `days_active` to 15.
- A few test functions are named `tests_*`; pytest still collects them because the default `python_functions` pattern is `test*`.
- Failing tests can be the intended state: the history alternates `🛑🧪 Fail tests` and `✅ Pass tests` commits, so check `git log -1` and the newest test before treating a failure as a regression.
