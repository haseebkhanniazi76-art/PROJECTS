# 04 · Product Promotions

Applies a holiday discount to a product catalogue and exports the promotional price list to Excel.

## Overview

`product_promotions.py` loads `products.csv`, selects the **electronics** items, applies a **20 % discount** through a `Product` class, flags the rows as part of an active promotion, and exports the result to `holiday_promos.xlsx`.

## Concepts practiced

- Encapsulating pricing logic in a class (`apply_discount`)
- Filtering a DataFrame by category
- Computing derived values in a loop and assigning them back as a new column
- Exporting to Excel with `to_excel` (requires `openpyxl`)

## Data

`products.csv` — 5 products.

| Column       | Description                   |
| ------------ | ----------------------------- |
| `product-id` | Unique product number         |
| `category`   | `electronics`, `home`, `book` |
| `price`      | List price                    |

## How it works

1. Load the product list.
2. Keep only electronics products.
3. Create a `Product` object per row and call `apply_discount(20)`.
4. Store the new prices, add `Promo_Active = "Yes"`.
5. Export to `holiday_promos.xlsx` and print the table.

## Expected behaviour

| Product ID | Original | After 20 % off |
| ---------- | -------- | -------------- |
| 101        | 1200     | 960            |
| 103        | 300      | 240            |
| 105        | 850      | 680            |

## Run

```bash
pip install pandas openpyxl
cd 04-product-promotions
python product_promotions.py
```

## Known issues / next steps

This is a work-in-progress learning project and does not run end-to-end yet:

- The code uses `df["Category"]`, `r["prod_id"]` and the value `"Electronics"`, but the CSV has `category`, `product-id` and lowercase `electronics` → `KeyError`.
- `Product(r["price"], r["prod_id"], r["category"])` passes the arguments in the wrong order; the constructor expects `(product_id, category, price)`.
- Discounted prices are written to a new `Price` column instead of updating the existing `price` column, which would leave two price columns in the export.

## Folder contents

```
04-product-promotions/
├── README.md
├── product_promotions.py
└── products.csv
```
