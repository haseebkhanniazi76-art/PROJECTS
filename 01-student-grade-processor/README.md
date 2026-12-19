# 01 · Student Grade Processor

A small data-processing script that reads raw student marks from a CSV file, handles missing scores, and works out whether each student passes or fails using an object-oriented design.

## Overview

`student_grades.py` loads `raw_grades.csv`, replaces missing scores with `0`, wraps every row in a `Student` object, and calculates a Pass/Fail status from the average of the Maths and Science scores (pass mark: **50**). The processed records are rebuilt into a new DataFrame and tagged with a `School_Year` column.

## Concepts practiced

- Classes, constructors (`__init__`) and instance methods
- Inheritance (`NewStudent` extends `Student`)
- Reading CSV files with **pandas** and handling missing values with `fillna`
- Looping over rows with `iterrows()`
- Building a DataFrame from a dictionary of lists and adding a new column

## Data

`raw_grades.csv` — 5 students.

| Column          | Description                          |
| --------------- | ------------------------------------ |
| `Student_Name`  | Name of the student                  |
| `Math_Score`    | Maths mark (blank for Bob)           |
| `Science_Score` | Science mark (blank for David)       |

## How it works

1. Read `raw_grades.csv` into a DataFrame.
2. Fill missing scores with `0`.
3. Create one `Student` object per row and call `check_status()`.
4. Rebuild a clean DataFrame from the objects and add `School_Year = "2023-2024"`.
5. Print the result.

## Expected behaviour

Once the script runs end-to-end, the calculation gives:

| Student | Math | Science | Average | Status |
| ------- | ---- | ------- | ------- | ------ |
| Alice   | 85   | 90      | 87.5    | Pass   |
| Bob     | 0    | 75      | 37.5    | Fail   |
| Charlie | 40   | 45      | 42.5    | Fail   |
| David   | 60   | 0       | 30.0    | Fail   |
| Eve     | 95   | 92      | 93.5    | Pass   |

> Design note: filling blanks with `0` treats a missing score as a zero mark, which pulls the average down. Using the mean of the available subject (or flagging the record) would be a fairer alternative.

## Run

```bash
pip install pandas
cd 01-student-grade-processor
python student_grades.py
```

## Known issues / next steps

This is a work-in-progress learning project and does not run end-to-end yet:

- The code reads `row["student_name"]`, `row["math_score"]`, `row["science_score"]`, but the CSV headers are `Student_Name`, `Math_Score`, `Science_Score` → `KeyError`.
- `NewStudent.add_status()` calls `s1.add_status()` on a plain `Student` object, and the `Status` column is never added to the final DataFrame.

## Folder contents

```
01-student-grade-processor/
├── README.md
├── student_grades.py
└── raw_grades.csv
```
