# Python Projects

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-2.0%2B-150458?logo=pandas&logoColor=white)

A collection of hands-on Python projects built while learning, from the first to the second semester. Each project turns a concept — classes, inheritance, file handling, data cleaning — into a small, working-style program with real CSV data.

## Projects

| #  | Project                                                          | What it does                                                         | Key concepts                          |
| -- | ---------------------------------------------------------------- | -------------------------------------------------------------------- | ------------------------------------- |
| 01 | [Student Grade Processor](01-student-grade-processor/)           | Fills missing marks and decides Pass / Fail from the average score   | Classes, inheritance, `fillna`        |
| 02 | [Café Inventory Manager](02-cafe-inventory-manager/)             | Deducts daily ingredient usage and writes an evening stock file      | Methods, guards, `.loc`, `to_csv`     |
| 03 | [Pet Shelter Adoptions](03-pet-shelter-adoptions/)               | Merges two shelters' records and records a dog adoption              | `pd.concat`, `dropna`, object state   |
| 04 | [Product Promotions](04-product-promotions/)                     | Applies a 20 % holiday discount to electronics and exports to Excel  | Filtering, `to_excel`                 |
| 05 | [Flight Delay Monitor](05-flight-delay-monitor/)                 | Finds the worst delayed flight and appends it to a log               | Conditional logic, `idxmax`, logging  |

## Practice & data work

| Folder                                                   | Description                                                                              |
| -------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| [OOP Fundamentals](oop-fundamentals/)                    | 2nd-semester practical covering encapsulation, inheritance, dunder methods and exceptions |
| [Pandas Data Cleaning](pandas-data-cleaning/)            | Raw vs. cleaned e-commerce order data (100 → 34 rows) with a documented cleaning review  |

## Repository structure

```
projects/
├── 01-student-grade-processor/    # student_grades.py + raw_grades.csv
├── 02-cafe-inventory-manager/     # cafe_inventory.py + morning_stock.csv
├── 03-pet-shelter-adoptions/      # pet_shelter.py + two shelter CSVs
├── 04-product-promotions/         # product_promotions.py + products.csv
├── 05-flight-delay-monitor/       # flight_delays.py + Arivals.csv
├── oop-fundamentals/              # oop_concepts.py
├── pandas-data-cleaning/
│   └── data/
│       ├── raw/                   # original messy data
│       └── cleaned/               # output of the cleaning pass
├── requirements.txt
└── README.md
```

Each project folder keeps its script and its CSV file side by side, and has its own README describing the goal, data, expected result and next steps.

## Getting started

```bash
git clone https://github.com/haseebkhanniazi76-art/projects.git
cd projects
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Run a project from inside its own folder so the CSV file is found:

```bash
cd 05-flight-delay-monitor
python flight_delays.py
```

Scripts that write output (`evening_Stock.csv`, `adopted_data.csv`, `holiday_promos.xlsx`, `severe_delays_log.csv`) create those files locally; they are listed in `.gitignore`.

## Project status

These are learning projects and still evolving. Projects 01 – 05 have a few known issues (mostly column-name mismatches between the code and the CSV files) that stop them from running end-to-end yet; each project's README lists the exact fixes. The OOP practical and the data-cleaning exercise are documented with review notes and next steps.

## Tech stack

- Python 3.10+
- pandas
- openpyxl (Excel export)

## Author

**haseebkhanniazi76-art** · [GitHub profile](https://github.com/haseebkhanniazi76-art)
