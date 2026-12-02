# Backlog

- [ ] Fix the `make mutants` gate: the final `expr "{mutmut results | wc -l}" == "0"` compares a literal string, so the target exits 1 even when no mutant survives (`Makefile`).
- [ ] Add a `.gitignore` for `__pycache__/`, `.pytest_cache/`, `.mypy_cache/`, `.mutmut-cache`, `coverage.xml`, and `tests/data/traps_info_updated.csv`, which `test_update_status_traps` never deletes.
- [ ] Replace the `description = "..."` placeholder in `pyproject.toml`, which is the summary published to PyPI.
- [ ] Pin the versions of the development tools installed in `Dockerfile` (black, flake8, mypy, mutmut, pylint) so a fresh CI image cannot break `make check` on its own.
- [ ] Pin the revision of `mvillasante/opencode_agents` cloned in `Dockerfile.dev` instead of tracking its default branch.
