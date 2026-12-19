# Pandas Data Cleaning — E-commerce Orders

A hands-on data-cleaning project using **pandas**: a messy table of 100 online orders (amounts in PKR) is cleaned by a single, repeatable script, `clean_data.py`.

## Quick start

```bash
pip install pandas numpy
cd pandas-data-cleaning
python clean_data.py
```

```
Raw data: (100, 20)
After removing duplicates: (92, 20)
Rows dropped (price/quantity/total not recoverable): 9
Cleaned data: (83, 20)
```

The cleaned file is written to `data/cleaned/PANDAS_cleaned_data.csv`.

## Datasets

| File                                   | Rows | Columns | Description                       |
| -------------------------------------- | ---- | ------- | --------------------------------- |
| `data/raw/PANDAS_raw_data.csv`         | 100  | 20      | Original, uncleaned order records |
| `data/cleaned/PANDAS_cleaned_data.csv` | 83   | 20      | Output of `clean_data.py`         |

## Problems found in the raw data

| Area               | Issue in the raw file                                                                                 |
| ------------------ | ----------------------------------------------------------------------------------------------------- |
| Duplicates         | 8 exact duplicate rows                                                                                |
| Missing / invalid  | Blank, `nan`, `N/A`, `UNKNOWN` and `ERROR` values spread across many columns                          |
| Gender             | 10 spellings of two values (`M`, `m`, `MALE`, `Male`, `male`, `F`, `f`, `FEMALE`, `Female`, `female`) |
| Text formatting    | Leading/trailing spaces and mixed case in names, cities, categories and branches                      |
| Categorical labels | `cash_on_delivery` vs `COD`, `credit_card` vs `Credit Card`, `delivered` vs `Delivered`, etc.          |
| Yes/No flags       | `N`, `NO`, `No`, `no`, `Y`, `YES`, `Yes`, `yes` in the VIP and return columns                        |
| Prices             | Text such as `PKR 2500` and `UNKNOWN` inside a numeric column                                         |
| Discounts          | Mixed `20` and `20%` formats, plus blanks                                                             |
| Dates              | Two formats (`MM-DD-YY` and `DD/MM/YYYY`) and blanks                                                  |
| Numeric columns    | `ERROR` in `Total_Amount_PKR`, `N/A` in `Quantity_Ordered`                                            |

## Cleaning steps

`clean_data.py` works through these steps in order:

1. Load every column as text so pandas does not change anything while reading.
2. Strip extra spaces from all text columns.
3. Convert placeholders (`""`, `nan`, `N/A`, `UNKNOWN`, `ERROR`) into real missing values.
4. Remove duplicate rows (100 → 92).
5. Standardise names, cities, categories, branches and delivery status with `.str.title()`.
6. Map gender spellings to `Male` / `Female`.
7. Map payment methods to five labels: `COD`, `Credit Card`, `JazzCash`, `EasyPaisa`, `Bank Transfer`.
8. Map the VIP and return flags to `Yes` / `No`.
9. Strip `PKR` and `%` and convert price, discount, quantity, total, age, rating and shipping cost to numbers.
10. Rebuild missing price, quantity or total from the other two. In this dataset `Total_Amount_PKR = Quantity_Ordered × Unit_Price_PKR` holds on every row where all three are known.
11. Drop the 9 rows where two of those three values are missing and cannot be rebuilt (92 → 83).
12. Parse both date formats into ISO `YYYY-MM-DD`.
13. Fill remaining gaps (see below) and convert columns to their final data types.

### How missing values are handled

| Column                                  | Rule                                          |
| --------------------------------------- | --------------------------------------------- |
| `Customer_Age`, `Customer_Rating`, `Shipping_Cost_PKR` | Filled with the column median  |
| `Discount_Percent`                      | Filled with `0` (no discount recorded)        |
| `Customer_Feedback`                     | Filled with `No feedback`                     |
| `Return_Requested`                      | Filled with `Unknown` (no safe guess)         |
| `Order_Date`                            | Left empty (a date cannot be estimated)       |

## Results

| Aspect                | Before                         | After                                                          |
| --------------------- | ------------------------------ | -------------------------------------------------------------- |
| Rows                  | 100                            | 83                                                             |
| Duplicate rows        | 8                              | 0                                                              |
| Gender values         | 10 variants                    | 2 (`Male`, `Female`)                                           |
| Cities                | Mixed case, padded with spaces | 8 consistent city names                                        |
| Payment methods       | 7 variants                     | 5                                                              |
| Delivery status       | 7 variants                     | 5 (`Cancelled`, `Delivered`, `Pending`, `Returned`, `Shipped`) |
| VIP flag              | 8 variants                     | `Yes` / `No`                                                   |
| Order dates           | Two mixed formats              | ISO `YYYY-MM-DD` (15 rows still empty)                         |
| Price / quantity / total | Text and error markers      | Whole numbers, `Total = Quantity × Price` on every row         |

## Data dictionary

| Column                | Meaning                                              |
| --------------------- | ---------------------------------------------------- |
| `Transaction_ID`      | Unique order identifier                              |
| `Customer_Name`       | Customer's name                                      |
| `Customer_Age`        | Age in years                                         |
| `Gender`              | `Male` / `Female`                                    |
| `City`                | Delivery city                                        |
| `Customer_Rating`     | Rating given by the customer                         |
| `Product_Category`    | Top-level product category                           |
| `Product_SubCategory` | Product sub-category                                 |
| `Quantity_Ordered`    | Units ordered                                        |
| `Unit_Price_PKR`      | Price per unit in Pakistani rupees                   |
| `Discount_Percent`    | Discount recorded for the order                      |
| `Total_Amount_PKR`    | Order total in PKR                                   |
| `Payment_Method`      | COD, Credit Card, JazzCash, EasyPaisa, Bank Transfer |
| `Order_Date`          | Date the order was placed (`YYYY-MM-DD`)             |
| `Delivery_Status`     | Cancelled, Delivered, Pending, Returned, Shipped     |
| `Shipping_Cost_PKR`   | Shipping fee in PKR                                  |
| `Is_VIP_Member`       | Whether the customer is a VIP member                 |
| `Customer_Feedback`   | Free-text feedback                                   |
| `Store_Branch`        | `Branch_A`, `Branch_B` or `Branch_C`                 |
| `Return_Requested`    | `Yes`, `No` or `Unknown`                             |

## Notes and limitations

- `Total_Amount_PKR` equals quantity × price, so the recorded discount is not applied to the total. Check how discounts should be handled before using the totals for revenue analysis.
- Median filling for age, rating and shipping cost is a simple choice; group-wise medians (for example by city) could be more accurate.
- 15 orders have no date, and 10 have `Unknown` return status, because the raw data gives no reliable way to recover them.

## Folder contents

```
pandas-data-cleaning/
├── README.md
├── clean_data.py
└── data/
    ├── raw/PANDAS_raw_data.csv
    └── cleaned/PANDAS_cleaned_data.csv
```
