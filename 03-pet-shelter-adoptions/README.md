# 03 · Pet Shelter Adoptions

Combines the records of two animal shelters into one dataset, models a rescue pet as an object, and records an adoption.

## Overview

`pet_shelter.py` reads data from **Shelter A** and **Shelter B**, merges the two tables, drops incomplete rows, and filters the dogs. The first available dog is turned into a `RescuePet` object, marked as adopted through `process_adoption()`, and the result is saved to `adopted_data.csv`.

## Concepts practiced

- Merging datasets with `pd.concat`
- Cleaning with `dropna`
- Filtering rows by category and copying safely with `.copy()`
- Object state changes (`adopted = False` → `True`)
- Creating a one-row DataFrame from an object and exporting it to CSV

## Data

Two CSV files with identical columns:

| Column        | Description              |
| ------------- | ------------------------ |
| `Pet Name`    | Name of the animal       |
| `Animal type` | `dog` or `cat`           |
| `Age-Year`    | Age in years             |

| File                | Records                                                  |
| ------------------- | -------------------------------------------------------- |
| `Shelter-a-data.csv`| buddy (dog, 3), misty (cat, 2), rex (dog, 5)             |
| `Shelter-b-data.csv`| charlie (cat, 1), luna (dog, age `none`), max (dog, 4)   |

## How it works

1. Load both shelter files.
2. Concatenate them and drop rows with missing values.
3. Keep only dogs.
4. Build a `RescuePet` from the first dog and call `process_adoption()`.
5. Save the adopted pet's details to `adopted_data.csv`.

## Expected behaviour

The first dog in the combined list, **buddy**, is marked as adopted, a confirmation message is printed, and `adopted_data.csv` is written with `Adoption_Status = True`.

## Run

```bash
pip install pandas
cd 03-pet-shelter-adoptions
python pet_shelter.py
```

## Known issues / next steps

This is a work-in-progress learning project and does not run end-to-end yet:

- **Column names** in the code (`Animal_Type`, `Pet_Name`, `Age_Years`) do not match the CSV headers (`Animal type`, `Pet Name`, `Age-Year`) → `KeyError`.
- **Value case:** the code filters for `"Dog"` but the data contains `"dog"`.
- `species=["Animal_Type"]` and `age=["Age_Years"]` pass list literals; they should read from `target_dog[...]`.
- Luna's age is the text `none`, which `dropna()` does not treat as missing — convert it with `pd.to_numeric(..., errors="coerce")` first.
- The closing `print("Current Dogs Available")` does not print any dogs yet.

## Folder contents

```
03-pet-shelter-adoptions/
├── README.md
├── pet_shelter.py
├── Shelter-a-data.csv
└── Shelter-b-data.csv
```
