from babel.dates import format_date
from datetime import datetime

from cat_data_tools.transform_effort_captures import inner_join_of_traps_and_cameras_dataframes


def compute_posterior_summary_for_cameras_and_traps(
    posterior_samples, traps_effort_and_captures_df, cameras_effort_and_captures_df
):
    combined = (
        inner_join_of_traps_and_cameras_dataframes(
            traps_effort_and_captures_df, cameras_effort_and_captures_df
        )
        .reset_index("Fecha")
        .rename(columns={"captures": "Capturas"})
    )
    time_series_dictionary = xxcompute_population_size_time_series(posterior_samples, combined)
    time_series_dictionary["Detections"] = combined.detections.to_list()
    summary = {
        "critical_effort": compute_traps_critical_effort(posterior_samples),
        "N0": compute_n0(posterior_samples),
        "r": compute_birth_rate(posterior_samples),
        "traps_q": compute_traps_catchability(posterior_samples),
        "cameras_q": compute_cameras_detectability(posterior_samples),
        "time_series": time_series_dictionary,
    }
    return summary


def compute_posterior_summary_for_traps(posterior_samples, traps_effort_and_captures_df):
    summary = {
        "critical_effort": compute_traps_critical_effort(posterior_samples),
        "N0": compute_n0(posterior_samples),
        "r": compute_birth_rate(posterior_samples),
        "traps_q": compute_traps_catchability(posterior_samples),
        "relative_width": 1,
        "time_series": xxcompute_population_size_time_series(
            posterior_samples, traps_effort_and_captures_df
        ),
    }
    return summary


def compute_posterior_summary(posterior_samples, effort_captures_df):
    summary = {
        "critical_effort": compute_critical_effort(posterior_samples),
        "N0": compute_n0(posterior_samples),
        "r": compute_birth_rate(posterior_samples),
        "q": compute_catchability(posterior_samples),
        "time_series": xxcompute_population_size_time_series(posterior_samples, effort_captures_df),
    }
    return summary


def compute_last_N_relative_width(time_series_dict):
    relative_with = (
        time_series_dict["population_size_percentile_97p5"][-1]
        - time_series_dict["population_size_percentile_0p25"][-1]
    ) / time_series_dict["population_size_percentile_50"][-1]
    return relative_with


def xxcompute_population_size_time_series(posterior_samples, effort_captures_df):
    population_size_columns = [
        column for column in posterior_samples.columns if column.startswith("N.")
    ]
    population_size_percentile_50 = posterior_samples[population_size_columns].median(axis=0)
    population_size_percentile_0p25 = posterior_samples[population_size_columns].quantile(0.025)
    population_size_percentile_97p5 = posterior_samples[population_size_columns].quantile(0.975)
    effort_captures_df["Fecha_datetime"] = effort_captures_df.Fecha.apply(datetime.fromisoformat)
    month_year_list = convert_date_to_month_year_format(effort_captures_df)
    spanish_month_year_list = convert_date_to_spanish_month_year_format(effort_captures_df)
    birth_rate = compute_birth_rate(posterior_samples)
    births = population_size_percentile_50 * birth_rate
    return {
        "population_size_percentile_0p25": population_size_percentile_0p25.to_list(),
        "population_size_percentile_50": population_size_percentile_50.to_list(),
        "population_size_percentile_97p5": population_size_percentile_97p5.to_list(),
        "Date": effort_captures_df.Fecha.to_list(),
        "MesAño": spanish_month_year_list,
        "MonthYear": month_year_list,
        "Births": births.to_list(),
        "Captures": effort_captures_df.Capturas.to_list(),
    }


def compute_population_size_time_series(posterior_samples, effort_captures_df):
    population_size_columns = [
        column for column in posterior_samples.columns if column.startswith("N.")
    ]
    population_size = posterior_samples[population_size_columns].median(axis=0)
    population_size_percentile_5 = posterior_samples[population_size_columns].quantile(0.05)
    population_size_percentile_95 = posterior_samples[population_size_columns].quantile(0.95)
    effort_captures_df["Fecha_datetime"] = effort_captures_df.Fecha.apply(datetime.fromisoformat)
    month_year_list = convert_date_to_month_year_format(effort_captures_df)
    spanish_month_year_list = convert_date_to_spanish_month_year_format(effort_captures_df)
    birth_rate = compute_birth_rate(posterior_samples)
    births = population_size * birth_rate
    return {
        "population_size_percentile_5": population_size_percentile_5.to_list(),
        "population_size": population_size.to_list(),
        "population_size_percentile_95": population_size_percentile_95.to_list(),
        "Date": effort_captures_df.Fecha.to_list(),
        "MesAño": spanish_month_year_list,
        "MonthYear": month_year_list,
        "Births": births.to_list(),
        "Captures": effort_captures_df.Capturas.to_list(),
    }


def convert_date_to_spanish_month_year_format(effort_captures_df):
    return [
        format_date(date, "MMMM YYYY", locale="es") for date in effort_captures_df.Fecha_datetime
    ]


def convert_date_to_month_year_format(effort_captures_df):
    return [date.strftime("%B %Y") for date in effort_captures_df.Fecha_datetime]


def compute_critical_effort(posterior_samples):
    return compute_critical_effort_for(posterior_samples, "q")


def compute_traps_critical_effort(posterior_samples):
    return compute_critical_effort_for(posterior_samples, "traps_q")


def compute_critical_effort_for(posterior_samples, key):
    posterior_df = posterior_samples.copy()
    r = posterior_df["r"]
    q = posterior_df[key]
    posterior_df["critical_effort"] = r / q
    return int(posterior_df.critical_effort.quantile(0.9).round(0))


def compute_n0(posterior_samples):
    return int(posterior_samples.N0.median().round(0))


def compute_birth_rate(posterior_samples):
    return posterior_samples.r.median()


def compute_catchability(posterior_samples):
    return compute_median_for_column(posterior_samples, "q")


def compute_traps_catchability(posterior_samples):
    return compute_median_for_column(posterior_samples, "traps_q")


def compute_cameras_detectability(posterior_samples):
    return compute_median_for_column(posterior_samples, "cameras_q")


def compute_median_for_column(posterior_samples, column_name):
    return posterior_samples[column_name].median()
