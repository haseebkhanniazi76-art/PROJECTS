# Pandas Data Cleaning — E-commerce Orders

A hands-on data-cleaning exercise using **pandas**: a messy, real-world-style table of 100 online orders (amounts in PKR) and its cleaned counterpart.

## Datasets

| File                                  | Rows | Columns | Description                         |
| ------------------------------------- | ---- | ------- | ----------------------------------- |
| `data/raw/PANDAS_raw_data.csv`        | 100  | 20      | Original, uncleaned order records   |
| `data/cleaned/PANDAS_cleaned_data.csv`| 34   | 21*     | Output after the cleaning pass      |

\* includes one stray extra column — see [Remaining clean-up](#remaining-clean-up).

## Problems found in the raw data

| Area                | Issue in the raw file                                                                                   |
| ------------------- | ------------------------------------------------------------------------------------------------------- |
| Duplicates          | 8 exact duplicate rows                                                                                  |
| Missing / invalid   | 68 of 100 rows contain a blank, `nan`, `N/A`, `UNKNOWN` or `ERROR` value                                |
| Gender              | 10 spellings of two values (`M`, `m`, `MALE`, `Male`, `male`, `F`, `f`, `FEMALE`, `Female`, `female`)   |
| Text formatting     | Leading/trailing spaces and mixed case in names, cities, categories and branches                        |
| Categorical labels  | `cash_on_delivery` vs `COD`, `credit_card` vs `Credit Card`, `delivered` vs `Delivered`, etc.            |
| Yes/No flags        | `N`, `NO`, `No`, `no`, `Y`, `YES`, `Yes`, `yes` for the VIP and return columns                         |
| Prices              | Text such as `PKR 2500` and `UNKNOWN` inside a numeric column                                           |
| Discounts           | Mixed `20` and `20%` formats, plus blanks                                                               |
| Dates               | Mixed formats (`MM-DD-YY` and `DD/MM/YYYY`) and blanks                                                  |
| Numeric columns     | `ERROR` in `Total_Amount_PKR`, `N/A` in `Quantity_Ordered`                                              |

## What the cleaning pass achieved

| Aspect                | Before                         | After                                   |
| --------------------- | ------------------------------ | --------------------------------------- |
| Rows                  | 100                            | 34                                      |
| Gender values         | 10 variants                    | 2 (`M`, `F`)                            |
| Cities                | Mixed case, padded with spaces | 8 consistent city names                 |
| Delivery status       | 7 variants                     | 5 (`Cancelled`, `Delivered`, `Pending`, `Returned`, `Shipped`) |
| VIP / return flags    | 8 variants                     | `Yes` / `No`                            |
| Order dates           | Two mixed formats              | ISO `YYYY-MM-DD`                        |
| Unit price / quantity | Text and error markers         | Plain numbers (2 rows still blank)      |

## Data dictionary

| Column                | Meaning                                         |
| --------------------- | ----------------------------------------------- |
| `Transaction_ID`      | Unique order identifier                         |
| `Customer_Name`       | Customer's name                                 |
| `Customer_Age`        | Age in years                                    |
| `Gender`              | `M` / `F`                                       |
| `City`                | Delivery city                                   |
| `Customer_Rating`     | Rating given by the customer                    |
| `Product_Category`    | Top-level product category                      |
| `Product_SubCategory` | Product sub-category                            |
| `Quantity_Ordered`    | Units ordered                                   |
| `Unit_Price_PKR`      | Price per unit in Pakistani rupees              |
| `Discount_Percent`    | Discount applied                                |
| `Total_Amount_PKR`    | Order total in PKR                              |
| `Payment_Method`      | COD, credit card, JazzCash, EasyPaisa, bank transfer |
| `Order_Date`          | Date the order was placed                       |
| `Delivery_Status`     | Cancelled, Delivered, Pending, Returned, Shipped |
| `Shipping_Cost_PKR`   | Shipping fee in PKR                             |
| `Is_VIP_Member`       | Whether the customer is a VIP member            |
| `Customer_Feedback`   | Free-text feedback                              |
| `Store_Branch`        | `Branch_A`, `Branch_B` or `Branch_C`            |
| `Return_Requested`    | Whether a return was requested                  |

## Remaining clean-up

The cleaned file is a solid first pass but is not fully finished. Checking it against the raw data shows these gaps, which make good next steps:

- **Duplicates:** 2 duplicate rows remain (Transaction IDs `1009` and `1097`).
- **Names:** 9 names still have stray spaces and 13 are not title-cased (e.g. `ali riaz`).
- **Discounts:** 15 rows still show a `%` sign while others are plain numbers; strip it and store a numeric column.
- **Payment method:** casing is inconsistent (`COD`, `Credit Card`, `jazzcash`, `bank transfer`).
- **Blank values:** two rows (Transaction IDs `1049` and `1063`) still have an empty `Unit_Price_PKR` and `Total_Amount_PKR`.
- **Extra column:** an unnamed 21st column (a copy of `Product_SubCategory`) was created by a trailing comma in the header.
- **Row loss:** 66 % of rows were removed. Imputing values (for example, filling ratings with the median or recomputing `Total_Amount_PKR` from price × quantity × discount) would keep far more data.
- **Reproducibility:** the cleaning script itself is not in the repository yet. Adding a `clean_data.py` or a Jupyter notebook would make the process repeatable.

## Suggested pandas toolkit for the next iteration

```python
df = df.drop_duplicates()
df["Customer_Name"] = df["Customer_Name"].str.strip().str.title()
df["Discount_Percent"] = df["Discount_Percent"].astype(str).str.rstrip("%").astype(float)
df["Payment_Method"] = df["Payment_Method"].str.lower().replace({"cash_on_delivery": "cod"})
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
```

## Folder contents

```
pandas-data-cleaning/
├── README.md
└── data/
    ├── raw/PANDAS_raw_data.csv
    └── cleaned/PANDAS_cleaned_data.csv
```
