import pandas as pd


def summarize_effort_captures(effort_data):
    monthly_data = sum_monthly_effort_and_captures(effort_data)
    monthly_data = add_date_column(monthly_data)
    monthly_data = monthly_data[["Esfuerzo", "Capturas", "Fecha"]]
    return monthly_data


def summarize_effort_captures_and_add_trappers(monthly_trappers, effort_data):
    monthly_data = summarize_effort_captures(effort_data)
    return monthly_data.join(monthly_trappers.set_index("Fecha"), on="Fecha")


def add_date_column(monthly_data):
    monthly_data_reseted_index = monthly_data.reset_index()
    monthly_data_reseted_index["Fecha"] = monthly_data_reseted_index.month_and_year + "-01"
    return monthly_data_reseted_index


def sum_monthly_effort_and_captures(effort_data: pd.DataFrame):
    effort_data["month_and_year"] = effort_data.Fecha.str[:7]
    monthly_grouped_data = effort_data.groupby(by="month_and_year")
    return monthly_grouped_data.sum(numeric_only=True)
