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

1. Load the product list and rename `product-id` to `product_id`.
2. Keep only electronics products.
3. Create a `Product` object per row and call `apply_discount(20)`.
4. Store the new prices in `discounted_price` and add `Promo_Active = "Yes"`.
5. Export to `holiday_promos.xlsx` and print the table.

## Sample output

| product_id | category    | price | discounted_price | Promo_Active |
| ---------- | ----------- | ----- | ---------------- | ------------ |
| 101        | electronics | 1200  | 960.0            | Yes          |
| 103        | electronics | 300   | 240.0            | Yes          |
| 105        | electronics | 850   | 680.0            | Yes          |

## Run

```bash
pip install pandas openpyxl
cd 04-product-promotions
python product_promotions.py
```

## Folder contents

```
04-product-promotions/
├── README.md
├── product_promotions.py
└── products.csv
```
