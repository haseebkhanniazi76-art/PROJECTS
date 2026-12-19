# 01 · Student Grade Processor

A small data-processing script that reads raw student marks from a CSV file, handles missing scores, and works out whether each student passes or fails using an object-oriented design.

## Overview

`student_grades.py` loads `raw_grades.csv`, replaces missing scores with `0`, wraps every row in a `NewStudent` object, and calculates a Pass/Fail status from the average of the Maths and Science scores (pass mark: **50**). The processed records are rebuilt into a new DataFrame and tagged with a `School_Year` column.

## Concepts practiced

- Classes, constructors (`__init__`) and instance methods
- Inheritance (`NewStudent` extends `Student`)
- Reading CSV files with **pandas** and handling missing values with `fillna`
- Looping over rows with `iterrows()`
- Building a DataFrame from a dictionary of lists and adding a new column

## Data

`raw_grades.csv` — 5 students.

| Column          | Description                    |
| --------------- | ------------------------------ |
| `Student_Name`  | Name of the student            |
| `Math_Score`    | Maths mark (blank for Bob)     |
| `Science_Score` | Science mark (blank for David) |

## How it works

1. Read `raw_grades.csv` into a DataFrame.
2. Fill missing scores with `0`.
3. Create one `NewStudent` object per row and call `add_status()`, which runs `check_status()` on the average score.
4. Rebuild a clean DataFrame from the objects and add `School_Year = "2023-2024"`.
5. Print the result.

## Sample output

```
  student_name  math_score  science_score status School_Year
0        Alice        85.0           90.0   Pass   2023-2024
1          Bob         0.0           75.0   Fail   2023-2024
2      Charlie        40.0           45.0   Fail   2023-2024
3        David        60.0            0.0   Fail   2023-2024
4          Eve        95.0           92.0   Pass   2023-2024
```

> Note: filling blanks with `0` treats a missing score as a zero mark, which pulls the average down. Using the available subject's score, or flagging the record for review, would be a fairer alternative.

## Run

```bash
pip install pandas
cd 01-student-grade-processor
python student_grades.py
```

## Folder contents

```
01-student-grade-processor/
├── README.md
├── student_grades.py
└── raw_grades.csv
```
