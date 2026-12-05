"""Load the prepared files and apply the project’s UTC period rules."""

import json
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA = PROJECT_ROOT / "data"
PROCESSED = DATA / "processed"
RESULTS = PROJECT_ROOT / "results"
FIGURES = PROJECT_ROOT / "figures"


def read_table(path, time_column=None):
    table = pd.read_csv(path)
    if time_column is not None:
        table[time_column] = pd.to_datetime(table[time_column], utc=True)
    return table


def load_split_rules():
    return json.loads((DATA / "split_rules.json").read_text(encoding="utf-8"))


def development_households():
    split = read_table(DATA / "household_split.csv")
    return split.loc[split["Cohort"].eq("DEVELOPMENT"), "LCLid"]


def load_training_hours():
    hourly = read_table(PROCESSED / "hourly_readings.csv", "hour_start")
    start, end = pd.to_datetime(load_split_rules()["periods"]["TRAIN"], utc=True)
    is_training = hourly["hour_start"].between(start, end, inclusive="left")
    is_development = hourly["LCLid"].isin(development_households())
    return hourly.loc[is_training & is_development], start, end


def hourly_index(start, end):
    return pd.date_range(start, end, freq="h", tz="UTC", inclusive="left")
