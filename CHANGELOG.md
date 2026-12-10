# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

### Fixed

### Changed

### Deprecated

### Removed

## [2.0.0] - 2026-12-10

### Changed
- `compute_posterior_summary_for_traps()` and `compute_posterior_summary_for_cameras_and_traps()` now return `relative_width`, the width of the last population-size estimate relative to its median.
- `compute_posterior_summary_for_traps()` and `compute_posterior_summary_for_cameras_and_traps()` now report `population_size_percentile_0p25`, `population_size_percentile_50`, `population_size_percentile_75`, `population_size_percentile_90`, `population_size_percentile_95` and `population_size_percentile_97p5` in `time_series`, together with `MesAño` and `MonthYear`; `population_size` is no longer returned.
- `write-filtered-monthly-summary-between-years` now accepts `Fecha` values in formats other than `YYYY-MM-DD`.

### Removed
- `write-posterior-samples-summary`, deprecated since 1.6.0; its functionality moves to the internals of the `eradication-stan` package.
- `write-effort-captures-from-traps-and-cameras-to-json-stan`, deprecated since 1.6.0; its functionality moves to the internals of the `eradication-stan` package.
- `write-effort-captures-as-json`, deprecated since 1.6.0; its functionality moves to the internals of the `eradication-stan` package.
- `filter-monthly-summary`, deprecated since 1.3.0; use `write-filtered-monthly-summary-between-years` instead.

## [1.6.1] - 2026-12-02

### Fixed
- `compute_posterior_summary_for_cameras_and_traps()` now joins traps and cameras on `Fecha`, so `time_series` keeps only the dates present in both tables and `Date`, `Captures` and `Detections` always have the same length.

## [1.6.0] - 2026-11-23

### Added
- Exported function `compute_posterior_summary_for_cameras_and_traps()` to summarise the posterior samples of the traps-and-cameras model: `critical_effort` from `traps_q`, the median `traps_q` and `cameras_q`, and the population size time series extended with camera `Detections`.
- Exported function `compute_posterior_summary_for_traps()` to summarise the posterior samples of the traps-only model: `critical_effort` and the median `traps_q` from the `traps_q` column, with the population size time series.
- Exported function `transform_effort_captures_to_dict()` to build the Stan-ready dictionary from a single effort and captures table, with `effort` and `captures` choosing the output key names.

### Deprecated
- CLI commands `write-posterior-samples-summary`, `write-effort-captures-from-traps-and-cameras-to-json-stan` and `write-effort-captures-as-json` now emit a deprecation warning; their functionality moves to internals of the `eradication-stan` package.

## [1.5.0] - 2026-09-23
### Added
- CLI command `write-effort-captures-from-traps-and-cameras-to-json-stan` to combine traps and cameras effort/captures summaries and write them as a JSON dictionary ready for Stan (`T`, `traps_effort`, `captures`, `cameras_effort`, `detections`).
- CLI command `write-monthly-summary-without-trappers` now accepts English column names (`Date`, `Total_individuals`, `Effort`) and adapts them to Spanish before summarizing.

## [1.4.0] - 2026-04-06
### Added
- CLI command `write-posterior-samples-summary` now returns `population_size_percentile_95`.

## [1.3.0] - 2026-04-01
### Added
- Deprecation warning for `filter-monthly-summary`.
- CLI command `write-filtered-monthly-summary-between-years` to replace the previous deprecated funcion.
- CLI command `write-filtered-data-between-dates`. Flexible function to filter data with "Fecha" as Date columns' name.

## [1.2.0] - 2026-03-26
### Added
- CLI command `write-posterior-samples-summary`. This function receives the posterior samples of `eradications_stan` model and writes a summary of the samples in a json file.

## [1.1.0] - 2026-03-24
### Added
- CLI command `write-trap-check-log`. This command receives a splitted daily positions and returns only the list of traps checked.

## [1.0.2] - 2026-03-09
### Fixed
- The function `summarize_effort_captures_and_add_trappers()` now joins the number of trappers by date, not by row.
## [1.0.1] - 2026-03-05
### Fixed
- Date column adapter in CLI commands `write-trap-daily-status` and `write-daily-effort-and-captures-summary-by-zone`. Now can receive Spanish and English date column names, and always returns them in Spanish.

## [1.0.0] - 2026-03-04
### Added
- CLI command `write-daily-effort-and-captures-summary-by-zone`.
- CLI command `write-trap-daily-status`.

### Removed
- Deprecated function `join-captures-with-traps-info` commands.

## [0.11.0] - 2026-02-24
### Added
- CLI command `write-effort-captures-as-json` to write effort captures as required by Stan.

### Changed
- Deprecation warnings for `join-captures-with-traps-info` commands. These commands will be removed in the next major release.

## [0.10.0] - 2025-06-04
### Added
- Add cli command `join-traps-positions-and-active-traps-by-id-and-line`

## [0.9.2] - 2025-05-08

### Fixed
- Cli command `update-status-traps` order properly and keeps first ocurrence and changes in type of traps

## [0.9.1] - 2025-05-07

### Fixed
- Cli command `update-status-traps` keeps first ocurrence and changes in type of traps

## [0.9.0] - 2025-05-01

### Added
- Add cli command `update-status-traps`

## [0.8.0] - 2024-03-13

### Added
- Add cli command `join-traps-ids-and-daily-status`

## [0.7.1] - 2024-02-27

### Changed
- Use `select_captures_from_daily_status()` inside `join_trap_info_with_captures`

### Fixed
- List of traps had duplicated elements. Remove duplicate elements.

## [0.7.0] - 2024-02-27

### Added
- Add cli command `join-captures-with-traps-info`

## [0.6.1] - 2023-09-27

### Added
- Add cli object to executable path. This way we can use it without `typer-cli` 

## [0.6.0] - 2023-07-31

### Added

- `write-monthly-summary-without-trappers()` command


[Unreleased]: https://github.com/IslasGECI/cat_data_tools/compare/v2.0.0...HEAD
[2.0.0]: https://github.com/IslasGECI/cat_data_tools/compare/v1.6.1...v2.0.0
[1.6.1]: https://github.com/IslasGECI/cat_data_tools/compare/v1.6.0...v1.6.1
[1.6.0]: https://github.com/IslasGECI/cat_data_tools/compare/v1.5.0...v1.6.0
[1.5.0]: https://github.com/IslasGECI/cat_data_tools/compare/v1.4.0...v1.5.0
[1.4.0]: https://github.com/IslasGECI/cat_data_tools/compare/v1.3.0...v1.4.0
[1.3.0]: https://github.com/IslasGECI/cat_data_tools/compare/v1.2.0...v1.3.0
[1.2.0]: https://github.com/IslasGECI/cat_data_tools/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/IslasGECI/cat_data_tools/compare/v1.0.2...v1.1.0
[1.0.2]: https://github.com/IslasGECI/cat_data_tools/compare/v1.0.1...v1.0.2
[1.0.1]: https://github.com/IslasGECI/cat_data_tools/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/IslasGECI/cat_data_tools/compare/v0.11.0...v1.0.0
[0.11.0]: https://github.com/IslasGECI/cat_data_tools/compare/v0.10.0...v0.11.0
[0.10.0]: https://github.com/IslasGECI/cat_data_tools/compare/v0.9.2...v0.10.0
[0.9.2]: https://github.com/IslasGECI/cat_data_tools/compare/v0.9.1...v0.9.2
[0.9.1]: https://github.com/IslasGECI/cat_data_tools/compare/v0.9.0...v0.9.1
[0.9.0]: https://github.com/IslasGECI/cat_data_tools/compare/v0.8.0...v0.9.0
[0.8.0]: https://github.com/IslasGECI/cat_data_tools/compare/v0.7.1...v0.8.0
[0.7.1]: https://github.com/IslasGECI/cat_data_tools/compare/v0.7.0...v0.7.1
[0.7.0]: https://github.com/IslasGECI/cat_data_tools/compare/v0.6.1...v0.7.0
[0.6.1]: https://github.com/IslasGECI/cat_data_tools/compare/v0.6.0...v0.6.1
[0.6.0]: https://github.com/IslasGECI/cat_data_tools/compare/v0.5.0...v0.6.0
