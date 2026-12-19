# 02 · Café Inventory Manager

A stock-keeping script that models café ingredients as objects, deducts the quantity used during the day, and writes an updated evening stock file.

## Overview

`cafe_inventory.py` reads the morning stock list from `morning_stock.csv`, finds the coffee-bean row, and uses an `Ingredient` class to subtract the amount consumed (2.5 kg). If there is not enough stock, the class prints a warning instead of going negative. The updated table is saved as `evening_Stock.csv`.

## Concepts practiced

- Designing a class with state (`Qty_kg`, `cost_per_kg`) and behaviour (`use_item`)
- Guarding against invalid operations with conditional checks
- Renaming DataFrame columns
- Filtering rows with boolean masks and updating values with `.loc`
- Exporting results with `to_csv`

## Data

`morning_stock.csv` — 4 ingredients.

| Column        | Description            |
| ------------- | ---------------------- |
| `ingredents`  | Ingredient name        |
| `qty.kg`      | Quantity in stock (kg) |
| `cost-per-kg` | Cost per kilogram      |

Rows: coffee beans (10 kg), milk (20 kg), sugar (5 kg), cocoa powder (2.5 kg).

> The CSV keeps its original spelling (`ingredents`, `cofee beens`, `suger`). The script renames the columns on load and looks up the coffee row by that exact text.

## How it works

1. Load the morning stock CSV.
2. Rename the columns to `ingredient`, `current_quantity` and `cost_per_kg`.
3. Select the coffee-bean row and create an `Ingredient` object from it.
4. Call `use_item(2.5)` to deduct the day's usage.
5. Write the updated value back to the DataFrame and save `evening_Stock.csv`.

## Sample output

```
    ingredient  current_quantity  cost_per_kg
0  cofee beens               7.5         15.0
1         milk              20.0          2.5
2        suger               5.0          1.2
3  coca-powder               2.5         18.0
```

Coffee beans go from **10 kg → 7.5 kg**; every other ingredient is unchanged.

## Run

```bash
pip install pandas
cd 02-cafe-inventory-manager
python cafe_inventory.py
```

## Folder contents

```
02-cafe-inventory-manager/
├── README.md
├── cafe_inventory.py
└── morning_stock.csv
```
