import pandas as pd
import pytest

from cat_data_tools.summary_posterior_results import (
    compute_birth_rate,
    compute_catchability,
    compute_critical_effort,
    compute_last_N_relative_width,
    compute_n0,
    compute_population_size_time_series,
    compute_posterior_summary_for_cameras_and_traps,
    compute_posterior_summary_for_traps,
    compute_posterior_summary,
    compute_traps_critical_effort,
)

posterior_samples_traps_and_cameras = pd.read_csv(
    "tests/data/posterior_results_traps_and_cameras.csv"
)

traps_effort_and_captures_df = pd.read_csv("tests/data/monthly_effort_captures_for_tests.csv")


def test_compute_posterior_summary_for_cameras_and_traps():
    cameras_effort_and_captures_df = pd.read_csv("tests/data/cameras_monthly_effort_detections.csv")
    obtained = compute_posterior_summary_for_cameras_and_traps(
        posterior_samples_traps_and_cameras,
        traps_effort_and_captures_df,
        cameras_effort_and_captures_df,
    )
    expected_keys = [
        "critical_effort",
        "r",
        "traps_q",
        "cameras_q",
        "N0",
        "relative_width",
        "time_series",
    ]
    assert set(obtained.keys()) == set(expected_keys)
    expected_time_series_length = 35
    assert all(
        len(obtained["time_series"][key]) == expected_time_series_length
        for key in ["Date", "Captures", "Detections"]
    )
    assert isinstance(obtained["critical_effort"], int)
    assert isinstance(obtained["traps_q"], float)
    assert isinstance(obtained["cameras_q"], float)
    assert isinstance(obtained["relative_width"], float)

    obtained = compute_posterior_summary_for_cameras_and_traps(
        posterior_samples_traps_and_cameras,
        traps_effort_and_captures_df,
        cameras_effort_and_captures_df.iloc[:-2],
    )
    expected_time_series_length = 33
    assert all(
        len(obtained["time_series"][key]) == expected_time_series_length
        for key in ["Date", "Captures", "Detections"]
    )


def test_compute_posterior_summary_for_traps():
    obtained = compute_posterior_summary_for_traps(
        posterior_samples_traps_and_cameras,
        traps_effort_and_captures_df,
    )
    expected_keys = ["critical_effort", "r", "traps_q", "N0", "time_series", "relative_width"]
    assert set(obtained.keys()) == set(expected_keys)
    assert isinstance(obtained["traps_q"], float)
    assert isinstance(obtained["relative_width"], float)


posterior_samples = pd.read_csv("tests/data/posterior_results.csv")
effort_captures_df = pd.read_csv("tests/data/monthly_effort_captures_for_tests.csv")


def test_compute_posterior_summary():
    obtained = compute_posterior_summary(posterior_samples, effort_captures_df)
    expected_keys = ["critical_effort", "r", "q", "N0", "time_series"]
    assert set(obtained.keys()) == set(expected_keys)


def test_compute_population_size_time_series():
    expected_series_length = 35
    obtained = compute_population_size_time_series(posterior_samples, effort_captures_df)
    expected_time_series_keys = [
        "population_size_percentile_0p25",
        "population_size_percentile_50",
        "population_size_percentile_75",
        "population_size_percentile_90",
        "population_size_percentile_95",
        "population_size_percentile_97p5",
        "Date",
        "MesAño",
        "MonthYear",
        "Births",
        "Captures",
    ]

    assert obtained["MonthYear"][0] == "April 2023"
    assert obtained["MesAño"][0] == "abril 2023"
    assert set(obtained.keys()) == set(expected_time_series_keys)
    assert len(obtained["population_size_percentile_50"]) == expected_series_length
    assert len(obtained["Date"]) == expected_series_length
    assert isinstance(obtained["population_size_percentile_50"], list)
    assert_percentiles_order(
        obtained["population_size_percentile_50"], obtained["population_size_percentile_97p5"]
    )
    assert_percentiles_order(
        obtained["population_size_percentile_0p25"], obtained["population_size_percentile_97p5"]
    )


def assert_percentiles_order(percentile_x, percentile_y):
    assert all(row1 < row2 for row1, row2 in zip(percentile_x, percentile_y))


def test_compute_critical_effort():
    obtained = compute_critical_effort(posterior_samples)
    assert isinstance(obtained, int)
    expected_critical_effort = 10185
    assert obtained == expected_critical_effort


def test_compute_traps_critical_effort():
    obtained = compute_traps_critical_effort(posterior_samples_traps_and_cameras)
    assert isinstance(obtained, int)
    expected_critical_effort = 10185
    assert obtained == expected_critical_effort


def test_compute_n0():
    obtained = compute_n0(posterior_samples)
    assert isinstance(obtained, int)
    expected_n0 = 72
    assert obtained == expected_n0


def test_compute_birth_rate():
    obtained = compute_birth_rate(posterior_samples)
    assert isinstance(obtained, float)
    expected_r = 0.27993238
    assert pytest.approx(obtained, rel=0.05) == expected_r


def test_compute_catchability():
    obtained = compute_catchability(posterior_samples)
    assert isinstance(obtained, float)
    expected_q = 2.8105986e-05
    assert pytest.approx(obtained, rel=0.05) == expected_q


def test_compute_last_N_relative_width():
    time_series_dict = {
        "population_size_percentile_0p25": [10, 20, 30],
        "population_size_percentile_50": [11, 22, 33],
        "population_size_percentile_97p5": [15, 25, 35],
    }
    obtained = compute_last_N_relative_width(time_series_dict)
    assert isinstance(obtained, float)
    expected_last_relative_width = 0.151515
    assert pytest.approx(obtained, rel=0.05) == expected_last_relative_width
