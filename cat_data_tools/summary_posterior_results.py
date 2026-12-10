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
    time_series_dictionary = compute_population_size_time_series(posterior_samples, combined)
    time_series_dictionary["Detections"] = combined.detections.to_list()
    summary = {
        "critical_effort": compute_traps_critical_effort(posterior_samples),
        "N0": compute_n0(posterior_samples),
        "r": compute_birth_rate(posterior_samples),
        "traps_q": compute_traps_catchability(posterior_samples),
        "cameras_q": compute_cameras_detectability(posterior_samples),
        "relative_width": compute_last_N_relative_width(time_series_dictionary),
        "time_series": time_series_dictionary,
    }
    return summary


def compute_posterior_summary_for_traps(posterior_samples, traps_effort_and_captures_df):
    time_series_dict = compute_population_size_time_series(
        posterior_samples, traps_effort_and_captures_df
    )
    summary = {
        "critical_effort": compute_traps_critical_effort(posterior_samples),
        "N0": compute_n0(posterior_samples),
        "r": compute_birth_rate(posterior_samples),
        "traps_q": compute_traps_catchability(posterior_samples),
        "relative_width": compute_last_N_relative_width(time_series_dict),
        "time_series": time_series_dict,
    }
    return summary


def compute_posterior_summary(posterior_samples, effort_captures_df):
    summary = {
        "critical_effort": compute_critical_effort(posterior_samples),
        "N0": compute_n0(posterior_samples),
        "r": compute_birth_rate(posterior_samples),
        "q": compute_catchability(posterior_samples),
        "time_series": compute_population_size_time_series(posterior_samples, effort_captures_df),
    }
    return summary


def compute_last_N_relative_width(time_series_dict):
    upper_bound = time_series_dict["population_size_percentile_97p5"][-1]
    lower_bound = time_series_dict["population_size_percentile_0p25"][-1]
    median = time_series_dict["population_size_percentile_50"][-1]
    relative_width = (upper_bound - lower_bound) / median
    return relative_width


def compute_population_size_time_series(posterior_samples, effort_captures_df):
    effort_captures_df_copy = effort_captures_df.copy()
    population_size_percentile_0p25 = compute_population_size_quantile(posterior_samples, 0.025)
    population_size_percentile_50 = compute_population_size_quantile(posterior_samples, 0.50)
    population_size_percentile_75 = compute_population_size_quantile(posterior_samples, 0.75)
    population_size_percentile_90 = compute_population_size_quantile(posterior_samples, 0.90)
    population_size_percentile_95 = compute_population_size_quantile(posterior_samples, 0.95)
    population_size_percentile_97p5 = compute_population_size_quantile(posterior_samples, 0.975)
    births = compute_births(posterior_samples, population_size_percentile_50)
    return {
        "population_size_percentile_0p25": population_size_percentile_0p25,
        "population_size_percentile_50": population_size_percentile_50,
        "population_size_percentile_75": population_size_percentile_75,
        "population_size_percentile_90": population_size_percentile_90,
        "population_size_percentile_95": population_size_percentile_95,
        "population_size_percentile_97p5": population_size_percentile_97p5,
        "Date": effort_captures_df_copy.Fecha.to_list(),
        "MesAño": convert_date_to_spanish_month_year_format(effort_captures_df_copy.Fecha),
        "MonthYear": convert_date_to_month_year_format(effort_captures_df_copy.Fecha),
        "Births": births,
        "Captures": effort_captures_df_copy.Capturas.to_list(),
    }


def compute_births(posterior_samples, population_size_percentile):
    birth_rate = compute_birth_rate(posterior_samples)
    births = [n_t * birth_rate for n_t in population_size_percentile]
    return births


def compute_population_size_quantile(posterior_samples, quantile):
    population_size_columns = [
        column for column in posterior_samples.columns if column.startswith("N.")
    ]
    return posterior_samples[population_size_columns].quantile(quantile).to_list()


def convert_date_to_spanish_month_year_format(isodates_string):
    dates = isodates_string.apply(datetime.fromisoformat)
    return [format_date(date, "MMMM YYYY", locale="es") for date in dates]


def convert_date_to_month_year_format(isodates_string):
    dates = isodates_string.apply(datetime.fromisoformat)
    return [date.strftime("%B %Y") for date in dates]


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
