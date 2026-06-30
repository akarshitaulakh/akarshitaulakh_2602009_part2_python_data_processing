# Python Data Processing Without Pandas

## Student Details

**Student Name:** Akarshit Aulakh
**Student ID:** 2602009

## Assignment Title

Part 2: Python Data Processing Without Pandas

## Problem Summary

This project is a Python data-processing pipeline for a business order dataset. The program reads raw CSV files, cleans the data, rejects invalid records, creates a cleaned orders dataset, and generates a business summary report.

The project does not use pandas. It uses core Python concepts such as lists, dictionaries, loops, functions, file handling, exception handling, and the built-in `csv` module.

## Dataset Description

The project uses two input CSV files stored inside the `data/` folder.

### raw_orders.csv

This file contains raw business order records. It includes at least 60 rows and the following columns:

```text
order_id
customer_id
customer_name
city
product_id
quantity
unit_price
order_status
payment_method
order_date
```

### product_master.csv

This file contains product reference data. It includes at least 10 products and the following columns:

```text
product_id
product_name
category
standard_price
```

The `product_master.csv` file is used to check whether product IDs are valid and whether the unit price in the order file matches the standard product price.

## File Structure

```text
akarshitaulakh_2602009_part2_python_data_processing/
│
├── README.md
├── main.py
├── src/
│   ├── __init__.py
│   ├── loader.py
│   ├── cleaner.py
│   ├── analyzer.py
│   └── reporter.py
├── data/
│   ├── raw_orders.csv
│   └── product_master.csv
├── outputs/
│   ├── cleaned_orders.csv
│   ├── rejected_records.csv
│   ├── summary_report.txt
│   └── screenshots/
└── tests/
    └── test_cases.md
```

## File Explanation

### main.py

This file starts the program. It calls the `load()` function from `src/__init__.py`.

### src/**init**.py

This file controls the full pipeline. It loads the data, cleans and validates the orders, creates the business summary, and saves the output files.

### src/loader.py

This file reads the CSV files from the `data/` folder using the built-in `csv` module. It returns the data as lists of dictionaries.

### src/cleaner.py

This file cleans and validates the raw order records. It trims spaces, fixes casing, standardizes values, checks duplicate order IDs, validates quantities, validates dates, checks product IDs, checks prices, calculates total amount, and separates valid and rejected records.

### src/analyzer.py

This file creates the business summary using the cleaned and rejected data. It calculates revenue totals, revenue by category, revenue by city, payment method counts, top customers, highest selling product, highest revenue category, and rejection reason counts.

### src/reporter.py

This file writes the output files into the `outputs/` folder.

### data/raw_orders.csv

This file contains the intentionally messy raw order data.

### data/product_master.csv

This file contains valid product information and standard prices.

### outputs/cleaned_orders.csv

This file contains only valid cleaned order records.

### outputs/rejected_records.csv

This file contains invalid records and their rejection reasons.

### outputs/summary_report.txt

This file contains the business summary report.

### outputs/screenshots/

This folder contains screenshots of the program running and generated outputs.

### tests/test_cases.md

This file contains manual test cases for checking the project.

## How to Run the Project

1. Open the project folder in VS Code or another editor.
2. Open the terminal inside the project folder.
3. Make sure the following files are present:

```text
data/raw_orders.csv
data/product_master.csv
```

1. Run the program using:

```bash
python main.py
```

1. After the program runs successfully, check the `outputs/` folder.

The program will generate:

```text
outputs/cleaned_orders.csv
outputs/rejected_records.csv
outputs/summary_report.txt
```

## Intentionally Added Data Quality Issues

The raw dataset intentionally includes data quality issues so that the cleaning pipeline can detect and handle them.

The following issues were added:

1. Duplicate order IDs
2. Missing customer names
3. Missing city values
4. Inconsistent city spellings, such as `Banglore`, `Bombay`, and `Calcutta`
5. Extra spaces before and after values
6. Incorrect casing in names, cities, order statuses, and payment methods
7. Quantity as `0`
8. Negative quantity
9. Unit price mismatch with product master
10. Invalid order status
11. Invalid payment method
12. Invalid date format
13. Invalid product ID
14. Invalid unit price values

## Cleaning Rules Applied

The following cleaning rules are applied:

1. Extra spaces are removed from values.
2. Customer names are converted to title case.
3. City names are converted to title case.
4. Common city spelling issues are corrected:
   - `Banglore` is changed to `Bengaluru`
   - `Bombay` is changed to `Mumbai`
   - `Calcutta` is changed to `Kolkata`
5. Product IDs are converted to uppercase.
6. Order status values are standardized to title case.
7. Payment method values are standardized to title case.
8. Unit prices are formatted to two decimal places.
9. Total amount is calculated for valid records.
10. Product name and category are added from the product master file.

## Rejection Rules Applied

A record is rejected if it contains one or more major data quality issues.

The rejection rules include:

1. Duplicate order ID
2. Missing customer name
3. Missing city
4. Invalid product ID
5. Quantity less than or equal to 0
6. Quantity that cannot be converted to a number
7. Invalid unit price
8. Unit price mismatch with product master
9. Invalid order status
10. Invalid payment method
11. Invalid date format

If a record has multiple problems, all major rejection reasons are saved in the `rejection_reasons` column.

Example:

```text
Missing customer name; Invalid quantity; Invalid date format
```

## Output Files

### cleaned_orders.csv

The cleaned file contains valid records only.

It includes the following columns:

```text
order_id
customer_id
customer_name
city
product_id
product_name
category
quantity
unit_price
total_amount
order_status
payment_method
order_date
```

### rejected_records.csv

The rejected file contains invalid records and the reason for rejection.

It includes all cleaned fields plus:

```text
rejection_reasons
```

### summary_report.txt

The summary report includes:

1. Total raw records
2. Total cleaned records
3. Total rejected records
4. Total revenue from completed orders
5. Revenue by category
6. Revenue by city
7. Number of orders by payment method
8. Top 3 customers by total spend
9. Product with highest quantity sold
10. Category with highest revenue
11. Count of rejected records by rejection reason
12. Business insights written in plain English

## Business Summary Calculations

### Total Revenue from Completed Orders

Only orders with order status `Completed` are included in completed revenue.

```text
Total revenue = sum of total_amount for completed orders
```

### Revenue by Category

Revenue is grouped by product category for completed orders.

### Revenue by City

Revenue is grouped by city for completed orders.

### Number of Orders by Payment Method

The program counts how many cleaned orders used each payment method.

### Top 3 Customers by Total Spend

The program adds the total completed order amount for each customer and shows the top 3 customers.

### Product with Highest Quantity Sold

The program adds quantity sold for each product and returns the product with the highest total quantity.

### Category with Highest Revenue

The program compares category revenue and returns the category with the highest revenue.

### Count of Rejected Records by Rejection Reason

The program counts each rejection reason separately, even when one row has multiple rejection reasons.

## Sample Output

After running the program, the terminal output should look similar to this:

```text
-------------------------------------------------
Starting Python data processing pipeline
-------------------------------------------------
1: Loading data
Raw order records loaded: 60
Product records loaded: 10
-------------------------------------------------
2: Cleaning and validating orders
Cleaned records: 45
Rejected records: 15
-------------------------------------------------
3: Creating business summary
Business summary created
-------------------------------------------------
4: Saving output files
Cleaned orders saved to outputs/cleaned_orders.csv
Rejected records saved to outputs/rejected_records.csv
Summary report saved to outputs/summary_report.txt
-------------------------------------------------
Pipeline finished successfully.
```

The exact cleaned and rejected counts may be different depending on the final dataset.

## Screenshots

Screenshots are placed inside:

```text
outputs/screenshots/
```

## Key Business Insights

The summary report includes at least three business insights. Example insights include:

1. The category with the highest revenue shows which product group is most valuable to the business.
2. The product with the highest quantity sold shows which product has the highest demand.
3. The number of rejected records shows the quality level of the raw order data.
4. Revenue by city helps identify strong business locations.
5. Payment method counts help understand customer payment preferences.

## Assumptions Made

The following assumptions were made:

1. The correct date format is `YYYY-MM-DD`.
2. Quantity must be greater than 0.
3. Product IDs must exist in `product_master.csv`.
4. Unit price in raw orders must match the standard price in `product_master.csv`.
5. Only completed orders are used for revenue calculations.
6. Cancelled, pending, shipped, returned, and delivered orders are kept as valid if all data fields are correct, but they are not counted in completed revenue unless the status is `Completed`.
7. Duplicate order IDs are rejected after the first occurrence.
8. Missing customer name and missing city make a record invalid.
9. The project uses simple business rules for learning purposes.
10. The program is designed for small coursework datasets and does not use pandas.
