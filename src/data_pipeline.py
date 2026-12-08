from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer
import pandas as pd
import numpy as np
from pathlib import Path
import os

# config
BASE_DIR = Path(__file__).resolve.parent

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


# Pipeline fuction steps
def normalize_datetime(X):
    """Convert Influx timestamp columns to UTC datetimes."""
    X = X.copy()

    for col in DATETIME_COLS:
        if col in X.columns:
            X[col] = pd.to_datetime(X[col], errors="coerce", utc=True)

    return X

def drop_duplicates(X):
    """Remove only rows that are identical across every column."""
    return X.drop_duplicates().copy()