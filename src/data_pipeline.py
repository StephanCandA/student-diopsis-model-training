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
    """
    df = df.copy()

    df["_time"] = pd.to_datetime(df["_time"], utc=True)

    # Parse photo timestamp from filename format YYYYMMDDHHMMSS
    photo = pd.to_datetime(
        df["photo_name"].astype("Int64").astype(str),
        format="%Y%m%d%H%M%S",
        errors="coerce"
    )

    # Convert local time to UTC
    photo = photo.dt.tz_localize("Europe/Amsterdam")
    df["photo_name_dt"] = photo.dt.tz_convert("UTC")

    return df

def filter_test_cameras(df):
    """
    Remove test and development cameras based on device_name.

    Matching is case-insensitive.
    """
    df = df.copy()

    if "device_name" not in df.columns:
        return df

    exclude_pattern = r"test|development"

    mask = (
        df["device_name"]
        .astype("string")
        .str.contains(exclude_pattern, case=False, na=False)
    )

    return df.loc[~mask].copy()

# Complete cleaning pipeline
pipeline = Pipeline(steps=[
    ("filter_test_cameras", FunctionTransformer(filter_test_cameras, validate=False)),
    ("normalize_datetime", FunctionTransformer(normalize_datetime, validate=False)),
    ("drop_duplicates", FunctionTransformer(drop_duplicates, validate=False)),
    ("parse_photo_datetime", FunctionTransformer(parse_photo_datetime, validate=False)),
])


def prepare_data(data):
    """Apply the cleaning pipeline to the complete dataset."""
    return pipeline.fit_transform(data)