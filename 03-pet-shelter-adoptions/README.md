# 03 · Pet Shelter Adoptions

Combines the records of two animal shelters into one dataset, models a rescue pet as an object, and records an adoption.

## Overview

`pet_shelter.py` reads data from **Shelter A** and **Shelter B**, merges the two tables, converts ages to numbers, and drops incomplete rows. The first available dog is turned into a `RescuePet` object, marked as adopted through `process_adoption()`, and saved to `adopted_data.csv`. The script finishes by listing the dogs still available.

## Concepts practiced

- Merging datasets with `pd.concat`
- Renaming columns and converting types with `pd.to_numeric(errors="coerce")`
- Cleaning with `dropna`
- Filtering rows by category and copying safely with `.copy()`
- Object state changes (`adopted = False` → `True`)
- Creating a one-row DataFrame from an object and exporting it to CSV

## Data

Two CSV files with identical columns:

| Column        | Description    |
| ------------- | -------------- |
| `Pet Name`    | Name of the animal |
| `Animal type` | `dog` or `cat` |
| `Age-Year`    | Age in years   |

| File                 | Records                                                |
| -------------------- | ------------------------------------------------------ |
| `Shelter-a-data.csv` | buddy (dog, 3), misty (cat, 2), rex (dog, 5)           |
| `Shelter-b-data.csv` | charlie (cat, 1), luna (dog, age `none`), max (dog, 4) |

## How it works

1. Load both shelter files and concatenate them.
2. Rename the columns and turn `Age_Years` into numbers. Luna's age (`none`) becomes missing, so her record is dropped.
3. Keep only dogs.
4. Build a `RescuePet` from the first dog and call `process_adoption()`.
5. Save the adopted pet's details to `adopted_data.csv` and print the dogs that remain.

## Sample output

```
the buddy of dog has been adopted.
Current Dogs Available
  Pet_Name  Age_Years
2      rex        5.0
5      max        4.0
```

`adopted_data.csv`:

```
Pet_Name,Animal_Type,Age_Years,Adoption_Status
buddy,dog,3.0,True
```

## Run

```bash
pip install pandas
cd 03-pet-shelter-adoptions
python pet_shelter.py
```

## Folder contents

```
03-pet-shelter-adoptions/
├── README.md
├── pet_shelter.py
├── Shelter-a-data.csv
└── Shelter-b-data.csv
```
