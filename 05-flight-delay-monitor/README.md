# 05 · Flight Delay Monitor

Finds the most severely delayed flight in a day's arrivals, classifies the delay, and appends it to a running log file.

## Overview

`flight_delays.py` reads arrivals data, treats missing delay values as on-time (`0`), keeps flights delayed by more than 30 minutes, and picks the worst one. A `Flight` object classifies the delay, and the record is appended to `severe_delays_log.csv`, which is created on first use.

## Concepts practiced

- Classes with branching logic (`check_severity`)
- Handling missing values with `fillna`
- Boolean filtering and `idxmax()` to find a maximum row
- Append-to-log pattern with `os.path.exists`, `pd.read_csv` and `pd.concat`
- Formatted output with f-strings

## Data

`Arivals.csv` — 5 flights.

| Column            | Description                        |
| ----------------- | ---------------------------------- |
| `flight_number`   | Flight code (e.g. `pk301`)         |
| `air_line`        | Airline name                       |
| `minutes_delayed` | Delay in minutes (blank = unknown) |

> The file keeps its original spelling `Arivals.csv` because the script reads it by that name.

## Severity rules

| Delay            | Message               |
| ---------------- | --------------------- |
| under 30 minutes | On time / minor delay |
| 30 – 60 minutes  | Standard warning      |
| over 60 minutes  | Severe warning        |

## Sample output

```
SEVERE WARNING: Flight ek602 is delayed by 120.0 mins!

Logged ek602 to 'severe_delays_log.csv'.

--- Final Arrivals Table ---
  Flight_Number         Air_Line  Minutes_Delayed
0         pk301              PIA             45.0
1         ek602         EMIRATES            120.0
2         qr440            QATAR              0.0
3         ba123  BRITISH AIRWAYS             15.0
4         ey222           EITHAD              0.0
```

Missing delays for QR440 and EY222 become `0`. Two flights exceed 30 minutes (PK301 at 45, EK602 at 120). EK602 is the worst, so it is reported and logged. Running the script again appends another row to the log.

## Run

```bash
pip install pandas
cd 05-flight-delay-monitor
python flight_delays.py
```

## Folder contents

```
05-flight-delay-monitor/
├── README.md
├── flight_delays.py
└── Arivals.csv
```
