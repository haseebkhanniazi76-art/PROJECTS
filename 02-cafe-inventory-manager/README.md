# 02 · Café Inventory Manager

A stock-keeping script that models café ingredients as objects, deducts the quantity used during the day, and writes an updated evening stock file.

## Overview

`cafe_inventory.py` reads the morning stock list from `morning_stock.csv`, finds the coffee-bean row, and uses an `Ingredient` class to subtract the amount consumed (2.5 kg). If there is not enough stock, the class prints a warning instead of going negative. The updated table is meant to be saved as `evening_Stock.csv`.

## Concepts practiced

- Designing a class with state (`Qty_kg`, `cost_per_kg`) and behaviour (`use_item`)
- Guarding against invalid operations with conditional checks
- Renaming DataFrame columns
- Filtering rows with boolean masks and updating values with `.loc`
- Exporting results with `to_csv`

## Data

`morning_stock.csv` — 4 ingredients.

| Column        | Description                     |
| ------------- | ------------------------------- |
| `ingredents`  | Ingredient name                 |
| `qty.kg`      | Quantity in stock (kg)          |
| `cost-per-kg` | Cost per kilogram               |

Rows: coffee beans (10 kg), milk (20 kg), sugar (5 kg), cocoa powder (2.5 kg).

## How it works

1. Load the morning stock CSV.
2. Rename the quantity column to `current_quantity`.
3. Select the coffee-bean row and create an `Ingredient` object from it.
4. Call `use_item(2.5)` to deduct the day's usage.
5. Write the updated value back to the DataFrame and save `evening_Stock.csv`.

## Expected behaviour

Coffee beans go from **10 kg → 7.5 kg**; every other ingredient stays unchanged.

## Run

```bash
pip install pandas
cd 02-cafe-inventory-manager
python cafe_inventory.py
```

## Known issues / next steps

This is a work-in-progress learning project and does not run yet:

- **Syntax errors:** a missing colon after the `if` in `use_item`, and unterminated strings/brackets in the lines that select and update the coffee-bean row.
- **Name mismatches:** the class is `Ingredient` but is called as `ingredient`; the method is `use_item` but called as `use_items`; `self.name` is used but the attribute is `self.ingredient`; `index=false` should be `index=False`; `column=` should be `columns=` in `rename`.
- **Data mismatches:** the code looks for `"cofee_beans"` and an `ingredient` column, while the CSV uses `cofee beens` and `ingredents`. The CSV headers also contain typos worth correcting at the source.

## Folder contents

```
02-cafe-inventory-manager/
├── README.md
├── cafe_inventory.py
└── morning_stock.csv
```
