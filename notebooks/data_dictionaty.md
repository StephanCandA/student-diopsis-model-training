
# Data Dictionary

## 1. General and Identification Fields

| Column | Type | Description | Unit | Relevance for failure prediction |
|---|---|---|---|---|
| `result` | `str` | | | |
| `table` | `int64` | Table number generated during query results. | - | |
| `_time` | `str` | Timestamp at which the measurement was recorded. | - | |
| `_start` | `str` | Start time of requested time interval. | - | |
| `_stop` | `str` | End time of requested time interval. | - | |
| `_measurement` | `str` | Type of measurement (e.g. sensors or weather). | - | |
| `device_name` | `str` | Name of source device. | - | |
| `key` | `str` | Unique identification code of a device. | - | |

## 2. Camera and Image Data

| Column | Type | Description | Unit | Relevance for failure prediction |
|---|---|---|---|---|
| `photo` | `float64` | Indicates whether a photo was captured (1 if True / NaN if False). | - | |
| `photo_area_count` | `float64` | Number of detected objects (insects) in image. | - | |
| `photo_brightness` | `float64` | Average brightness of image. | % | |
| `photo_change` | `float64` | Measurement of change in image compared to previous image. | % | |
| `photo_name` | `float64` | Image ID, a string consisting of the exact moment it was captured. | - | |

## 3. Electrical Power and LED System

| Column | Type | Description | Unit | Relevance for failure prediction |
|---|---|---|---|---|
| `current` | `float64` | Electrical current. | A | |
| `voltage` | `float64` | Electrical voltage. | V | |
| `power` | `float64` | Electrical power (voltage × current = watts). | W | |
| `led_channel_0_dc` – `led_channel_9_dc` | `float64` | LED duty cycle per wavelength channel. 0 = off, 50 = on for half of the time, 100 = continuously on. | % | |
| `led_pwm_freq_hz` | `float64` | PWM frequency of the LED control. | Hz | |

## 4. Environmental Measurements*
| Column | Type | Description | Unit | Relevance for failure prediction |
|---|---|---|---|---|
| `temperature` | `float64` | Environmental temperature read by device* | °C | |
| `light` | `float64` | Environmental light read by device | % | |

## 5. Environmental Measurements Weather API

| Column | Type | Description | Unit | Relevance for failure prediction |
|---|---|---|---|---|
| `weather_cloudiness` | `float64` | Cloud cover | % | |
| `weather_humidity` | `float64` | Humidity | % | |
| `weather_pressure` | `float64` | Atmospheric pressure | hPa | |
| `weather_rain_1h` | `float64` | Rainfall within the last hour | mm | |
| `weather_temperature` | `float64` | Environmental temperature read by API | °C | |
| `weather_temperature_feels_like` | `float64` | Outside temperature relative to what it feels like | °C | |
| `weather_temperature_max` | `float64` | Maximum temperature within time interval | °C | |
| `weather_temperature_min` | `float64` | Minimum temperature within time interval | °C | |
| `weather_wind_degrees` | `float64` | Wind direction (0 = north, 90 = east) | ° | |
| `weather_wind_gust` | `float64` | Wind gust speed | m/s | |
| `weather_wind_speed` | `float64` | Wind speed | m/s | |

## 6. System and Hardware Monitoring *

| Column | Type | Description | Unit | Relevance for failure prediction |
|---|---|---|---|---|
| `fw_version` | `float64` | Firmware version. | - | |
| `hw_version` | `float64` | Hardware version. | - | |
| `cpu_disk` | `float64` | Disk usage (percentage) | % | |
| `cpu_disk_gb` | `float64` | Disk usage (gigabytes) | Gb | |
| `cpu_load` | `float64` | CPU load | % or linux load average?* | |
| `cpu_memory_free` | `float64` | Available memory space. | % | |
| `cpu_swap_free` | `float64` | Available swap space. | % | |
| `cpu_temperature` | `float64` | Temperature of CPU. | °C | |
| `reboot` | `float64` | Boolean, indicates wether device rebooted or not (1 = True, NaN = False). | - | |
| `recover` | `float64` | Boolean, indicates that measurement was stored via CSV import process (1 = True, NaN = False). | - | |

## 7. Network and Connectivity

| Column | Type | Description | Unit | Relevance for failure prediction |
|---|---|---|---|---|
| `active_wifi_rssi` | `float64` | Signal strength of the active Wi-Fi connection. | dBm | |

## 8. GPS and Location Data

| Column | Type | Description | Unit | Relevance for failure prediction |
|---|---|---|---|---|
| `gps_lat` | `float64` | GPS latitude from device. | ° | |
| `gps_lon` | `float64` | GPS longitude from device. | ° | |
| `lat` | `float64` | Manually configured latitude. | ° | |
| `lon` | `float64` | Manually congiruded longitude. | ° | |


\* Units are indications based on common conventions and should be verified against the device or API documentation.

**Note:** A `-` indicates that the unit is an indication and does not signify a specific unit. Empty unit fields mean that the unit is unknown or not applicable.
