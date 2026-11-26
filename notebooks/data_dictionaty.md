# Data Dictionary

## General and Identification Fields**

| Column | Type | Description |
|---|---|---|
| `result` | `str` |  |
| `table` | `int64` | Table number generated during query results. |
| `_time` | `str` | Timestamp at which the measurement was recorded. |
| `_start` | `str` | Start time of requested time interval. |
| `_stop` | `str` | End time of requested time interval. |
| `_measurement` | `str` | Type of measurement (e.g. sensors or weather). |
| `device_name` | `str` | Name of source device. |
| `key` | `str` | Unique identification code of a device. |

## Camera and Image Information

| Column | Type | Description |
|---|---|---|
| `photo` | `float64` | Indicates wether a photo was captured (1 if True/NaN if False) |
| `photo_area_count` | `float64` | Number of detected objects (insects) in image. |
| `photo_brightness` | `float64` | Average brightness of image. |
| `photo_change` | `float64` | Measurement of change in image opposed to previous image. |
| `photo_name` | `float64` | Image ID, a string consisting the exact moment it was captured |

## Electrical and LED Measurements

| Column | Type | Description |
|---|---|---|
| `current` | `float64` | Electrical current in amperes.  |
| `voltage` | `float64` | Electrical voltage.  |
| `power` | `float64` | Electrical power (voltage * current = watts).|
| `led_channel_0_dc` - `led_channel_9_dc`  | `float64` | LED duty cycle (%) per wavelength channel. 0 = off, 50 = on for half of the time, 100 = continuously on.|
| `led_pwm_freq_hz` | `float64` | PWM frequency of the LED control, in hertz (Hz). |

## Temperature, Light and Network **

| Column | Type | Description |
|---|---|---|
| `temperature` | `float64` | |
| `light` | `float64` |  |
| `active_wifi_rssi` | `float64` | Signal strenght of the active Wi-Fi connection. |

## System and Hardware Status **

| Column | Type | Description |
|---|---|---|
| `fw_version` | `float64` | Firmware version. |
| `hw_version` | `float64` | Hardware version. |
| `cpu_disk` | `float64` | |
| `cpu_disk_gb` | `float64` | |
| `cpu_load` | `float64` | |
| `cpu_memory_free` | `float64` | |
| `cpu_swap_free` | `float64` |  |
| `cpu_temperature` | `float64` | |
| `reboot` | `float64` |  |
| `recover` | `float64` |  |

## GPS and Location Data **

| Column | Type | Description |
|---|---|---|
| `gps_lat` | `float64` | GPS latitude. |
| `gps_lon` | `float64` | GPS longitude. |
| `lat` | `float64` | Latitude. Not sure why there is two yet? |
| `lon` | `float64` | Longitude. Not sure why there is two yet? |

## Weather Data **

| Column | Type | Description |
|---|---|---|
| `weather_cloudiness` | `float64` | |
| `weather_humidity` | `float64` |  |
| `weather_pressure` | `float64` | |
| `weather_rain_1h` | `float64` | |
| `weather_temperature` | `float64` | |
| `weather_temperature_feels_like` | `float64` | |
| `weather_temperature_max` | `float64` | |
| `weather_temperature_min` | `float64` |  |
| `weather_wind_degrees` | `float64` | |
| `weather_wind_gust` | `float64` |  |
| `weather_wind_speed` | `float64` |  |

---

