# Backlog

- [ ] Fix the `make mutants` gate: the final `expr "{mutmut results | wc -l}" == "0"` compares a literal string, so the target exits 1 even when no mutant survives (`Makefile`).
- [ ] Add a `.gitignore` for `__pycache__/`, `.pytest_cache/`, `.mypy_cache/`, `.mutmut-cache`, `coverage.xml`, and `tests/data/traps_info_updated.csv`, which `test_update_status_traps` never deletes.
- [ ] Replace the `description = "..."` placeholder in `pyproject.toml`, which is the summary published to PyPI.
- [ ] Pin the versions of the development tools installed in `Dockerfile` (black, flake8, mypy, mutmut, pylint) so a fresh CI image cannot break `make check` on its own.
- [ ] Pin the revision of `mvillasante/opencode_agents` cloned in `Dockerfile.dev` instead of tracking its default branch.
- [ ] Declare `babel` in `pyproject.toml`: `summary_posterior_results.py` imports `babel.dates.format_date` but the dependency list only has numpy, pandas and typer (introduced in `abf1b86`).
- [ ] Implement `relative_width` in `compute_population_size_time_series`: `tests/test_summary_posterior_results.py` expects it but the function does not return it, leaving the suite red at `92c677f`.
- [ ] Stop `compute_population_size_time_series` from adding `Fecha_datetime` to the caller's DataFrame in place; `compute_posterior_summary_for_traps` passes the caller's data.
