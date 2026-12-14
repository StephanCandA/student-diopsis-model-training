from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer
import pandas as pd
import numpy as np
from pathlib import Path
import os

# Config
BASE_DIR = Path(__file__).resolve().parent

WEATHER_COLS = [
    "weather_cloudiness", "weather_humidity", "weather_pressure",
    "weather_rain_1h", "weather_temperature",
    "weather_temperature_feels_like", "weather_temperature_max",
    "weather_temperature_min", "weather_wind_speed",
    "weather_wind_gust", "weather_wind_degrees", "lat", "lon",
]

SENSOR_COLS = [
    "device_name", "key", "photo", "photo_area_count", "photo_brightness",
    "photo_change", "photo_name", "cpu_disk", "cpu_disk_gb", "cpu_load",
    "cpu_memory_free", "cpu_swap_free", "cpu_temperature", "current",
    "gps_lat", "gps_lon",
    *[f"led_channel_{i}_dc" for i in range(10)],
    "led_pwm_freq_hz", "light", "power", "reboot", "voltage", "recover",
]

DATETIME_COLS = ["_time", "_start", "_stop"]


# Pipeline function steps

def normalize_datetime(df):
    """Convert Influx timestamp columns to UTC datetimes."""
    df = df.copy()

    for col in DATETIME_COLS:
        if col in df.columns:
            df[col] = pd.to_datetime(
                df[col],
                errors="coerce",
                utc=True
            )

    return df


def drop_duplicates(df):
    """Remove only rows that are identical across every column."""
    return df.drop_duplicates().copy()


def parse_photo_datetime(df):
    """
    Parse photo_name using YYYYMMDDHHMMSS.

    Timestamps that appear to use Europe/Amsterdam local time
    are converted to UTC when they are more than 30 minutes
    ahead of the upload timestamp.
    """
    df = df.copy()

    if "photo_name" not in df.columns:
        return df

    df["photo_name_dt"] = pd.to_datetime(
        df["photo_name"].astype("string"),
        format="%Y%m%d%H%M%S",
        errors="coerce",
        utc=True
    )

    if "_time" in df.columns:
        delay_hours = (
            df["_time"] - df["photo_name_dt"]
        ).dt.total_seconds() / 3600

        local_tz_row_mask = (delay_hours < -0.5).fillna(False)

        if local_tz_row_mask.any():
            df.loc[local_tz_row_mask, "photo_name_dt"] = (
                df.loc[local_tz_row_mask, "photo_name_dt"]
                .dt.tz_localize(None)
                .dt.tz_localize(
                    "Europe/Amsterdam",
                    ambiguous="NaT",
                    nonexistent="NaT"
                )
                .dt.tz_convert("UTC")
            )

        week_start = df["_time"].min()
        week_end = df["_time"].max()

        df["is_photo_outlier"] = (
            (df["photo_name_dt"] < week_start) |
            (df["photo_name_dt"] > week_end)
        )

    return df


# Complete cleaning pipeline
pipeline = Pipeline(steps=[
    ("normalize_datetime", FunctionTransformer(normalize_datetime, validate=False)),
    ("drop_duplicates", FunctionTransformer(drop_duplicates, validate=False)),
    ("parse_photo_datetime", FunctionTransformer(parse_photo_datetime, validate=False)),
])


def prepare_data(data):
    """Apply the cleaning pipeline to the complete dataset."""
    return pipeline.fit_transform(data)