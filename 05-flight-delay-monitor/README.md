# 05 · Flight Delay Monitor

Finds the most severely delayed flight in a day's arrivals, classifies the delay, and appends it to a running log file.

## Overview

`flight_delays.py` reads arrivals data, treats missing delay values as on-time (`0`), keeps flights delayed by more than 30 minutes, and picks the worst one. A `Flight` object classifies the delay, and the record is appended to `severe_delays_log.csv`, creating the file on first use.

## Concepts practiced

- Classes with validation and branching logic (`check_severity`)
- Handling missing values with `fillna`
- Boolean filtering and `idxmax()` to find a maximum row
- Append-to-log pattern with `os.path.exists`, `pd.read_csv` and `pd.concat`
- Formatted output with f-strings

## Data

`Arivals.csv` — 5 flights.

| Column           | Description                          |
| ---------------- | ------------------------------------ |
| `flight_number`  | Flight code (e.g. `pk301`)           |
| `air_line`       | Airline name                         |
| `minutes_delayed`| Delay in minutes (blank = unknown)   |

> The file name keeps the original spelling `Arivals.csv` because the script reads it by that name.

## Severity rules

| Delay             | Message              |
| ----------------- | -------------------- |
| under 30 minutes  | On time / minor delay |
| 30 – 60 minutes   | Standard warning     |
| over 60 minutes   | Severe warning       |

## Expected behaviour

Missing delays for QR440 and EY222 become `0`. Two flights exceed 30 minutes (PK301 at 45, EK602 at 120). **EK602** is the worst, is reported as a severe delay, and is appended to `severe_delays_log.csv`.

## Run

```bash
pip install pandas
cd 05-flight-delay-monitor
python flight_delays.py
```

## Known issues / next steps

This is a work-in-progress learning project and does not run end-to-end yet:

- `pd.DataFrame(arrivals_data)` refers to a variable that does not exist; the data is already loaded into `df` from the CSV.
- `os` is used but never imported (`import os`).
- The code expects `Minutes_Delayed` and `Flight_Number`, but the CSV headers are `minutes_delayed` and `flight_number`.
- The message text says `SERVER WARNING`; it should read `SEVERE WARNING`.

## Folder contents

```
05-flight-delay-monitor/
├── README.md
├── flight_delays.py
└── Arivals.csv
```
