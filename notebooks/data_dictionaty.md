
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

## 4. Environmental Measurements

| Column | Type | Description | Unit | Relevance for failure prediction |
|---|---|---|---|---|
| `temperature` | `float64` | | °C | |
| `light` | `float64` | | | |
| `weather_cloudiness` | `float64` | | % | |
| `weather_humidity` | `float64` | | % | |
| `weather_pressure` | `float64` | | hPa | |
| `weather_rain_1h` | `float64` | | mm | |
| `weather_temperature` | `float64` | | °C | |
| `weather_temperature_feels_like` | `float64` | | °C | |
| `weather_temperature_max` | `float64` | | °C | |
| `weather_temperature_min` | `float64` | | °C | |
| `weather_wind_degrees` | `float64` | | ° | |
| `weather_wind_gust` | `float64` | | m/s* | |
| `weather_wind_speed` | `float64` | | m/s* | |

## 5. System and Hardware Monitoring

| Column | Type | Description | Unit | Relevance for failure prediction |
|---|---|---|---|---|
| `fw_version` | `float64` | Firmware version. | - | |
| `hw_version` | `float64` | Hardware version. | - | |
| `cpu_disk` | `float64` | | | |
| `cpu_disk_gb` | `float64` | | | |
| `cpu_load` | `float64` | | | |
| `cpu_memory_free` | `float64` | Available memory space. | %* | |
| `cpu_swap_free` | `float64` | Available swap space. | %* | |
| `cpu_temperature` | `float64` | Temperature of CPU. | °C | |
| `reboot` | `float64` | | | |
| `recover` | `float64` | | | |

## 6. Network and Connectivity

| Column | Type | Description | Unit | Relevance for failure prediction |
|---|---|---|---|---|
| `active_wifi_rssi` | `float64` | Signal strength of the active Wi-Fi connection. | dBm | |

## 7. GPS and Location Data

| Column | Type | Description | Unit | Relevance for failure prediction |
|---|---|---|---|---|
| `gps_lat` | `float64` | GPS latitude from device. | ° | |
| `gps_lon` | `float64` | GPS longitude from device. | ° | |
| `lat` | `float64` | Manually configured latitude. | ° | |
| `lon` | `float64` | Manually congiruded longitude. | ° | |


\* Units are indications based on common conventions and should be verified against the device or API documentation.

**Note:** A `-` indicates that the unit is an indication and does not signify a specific unit. Empty unit fields mean that the unit is unknown or not applicable.
