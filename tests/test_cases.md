# Test Cases

## Test Case 1: Valid Record

**Input condition:**

A raw order has all required fields filled correctly:

```text
order_id: O001
customer_id: C001
customer_name: Rahul Dua
city: Mumbai
product_id: P001
quantity: 2
unit_price: matches product master
order_status: Completed
payment_method: Credit Card
order_date: 2024-01-10
```

**Expected output:**

The record is saved in `outputs/cleaned_orders.csv`.

The record includes:

```text
product_name
category
total_amount
```

**Reason:**

The record has a valid product ID, valid quantity, valid unit price, valid order status, valid payment method, and valid date format.

---

## Test Case 2: Duplicate Order ID

**Input condition:**

Two records have the same `order_id`.

```text
First record order_id: O005
Second record order_id: O005
```

**Expected output:**

The first record is processed normally if valid.

The second record is saved in `outputs/rejected_records.csv` with:

```text
Duplicate order ID
```

**Reason:**

Order IDs should be unique. Duplicate records must not be silently deleted.

---

## Test Case 3: Missing Customer Name

**Input condition:**

A record has an empty customer name.

```text
customer_name:
```

**Expected output:**

The record is saved in `outputs/rejected_records.csv` with:

```text
Missing customer name
```

**Reason:**

Customer name is a required field.

---

## Test Case 4: Missing City

**Input condition:**

A record has an empty city value.

```text
city:
```

**Expected output:**

The record is saved in `outputs/rejected_records.csv` with:

```text
Missing city
```

**Reason:**

City is required for location-based business reporting.

---

## Test Case 5: Inconsistent City Spelling

**Input condition:**

A record contains a city spelling that is known and correctable.

```text
city: Banglore
```

**Expected output:**

The record is cleaned as:

```text
city: Bengaluru
```

If all other fields are valid, the record is saved in `outputs/cleaned_orders.csv`.

**Reason:**

The cleaning rules standardize common city spelling issues.

---

## Test Case 6: Extra Spaces and Incorrect Casing

**Input condition:**

A record contains extra spaces and inconsistent casing.

```text
customer_name: "  aKARSHITA uLAKH  "
city: "  mumbai  "
order_status: " completed "
payment_method: " credit card "
```

**Expected output:**

The record is cleaned as:

```text
customer_name: Rahul Dua
city: Mumbai
order_status: Completed
payment_method: Credit Card
```

If all other fields are valid, the record is saved in `outputs/cleaned_orders.csv`.

**Reason:**

The cleaning rules trim extra spaces and standardize casing.

---

## Test Case 7: Quantity Is Zero

**Input condition:**

A record has quantity equal to 0.

```text
quantity: 0
```

**Expected output:**

The record is saved in `outputs/rejected_records.csv` with:

```text
Invalid quantity
```

**Reason:**

Quantity must be greater than 0.

---

## Test Case 8: Negative Quantity

**Input condition:**

A record has a negative quantity.

```text
quantity: -3
```

**Expected output:**

The record is saved in `outputs/rejected_records.csv` with:

```text
Invalid quantity
```

**Reason:**

Negative quantity is not valid for an order.

---

## Test Case 9: Invalid Product ID

**Input condition:**

A record contains a product ID that does not exist in `product_master.csv`.

```text
product_id: P999
```

**Expected output:**

The record is saved in `outputs/rejected_records.csv` with:

```text
Product ID not found
```

**Reason:**

Each order product must exist in the product master file.

---

## Test Case 10: Invalid Payment Method

**Input condition:**

A record contains a payment method that is not allowed.

```text
payment_method: Bitcoin
```

**Expected output:**

The record is saved in `outputs/rejected_records.csv` with:

```text
Invalid payment method
```

**Reason:**

Only allowed payment methods should be accepted.

Allowed payment methods are:

```text
Credit Card
Debit Card
UPI
Net Banking
Cash On Delivery
```

---

## Test Case 11: Invalid Order Status

**Input condition:**

A record contains an order status that is not allowed.

```text
order_status: Refunded
```

**Expected output:**

The record is saved in `outputs/rejected_records.csv` with:

```text
Invalid order status
```

**Reason:**

Only allowed order statuses should be accepted.

Allowed statuses are:

```text
Pending
Shipped
Delivered
Cancelled
Returned
Completed
```

---

## Test Case 12: Unit Price Mismatch

**Input condition:**

A record contains a valid product ID, but the unit price does not match the product master standard price.

```text
product_id: P001
unit_price: different from standard_price in product_master.csv
```

**Expected output:**

The record is saved in `outputs/rejected_records.csv` with:

```text
Unit price mismatch
```

**Reason:**

The order unit price must match the standard product price.

---

## Test Case 13: Invalid Date Format

**Input condition:**

A record contains a date in the wrong format.

```text
order_date: 10/01/2024
```

**Expected output:**

The record is saved in `outputs/rejected_records.csv` with:

```text
Invalid date format
```

**Reason:**

The required date format is `YYYY-MM-DD`.

---

## Test Case 14: Revenue Calculation

**Input condition:**

A valid completed order has:

```text
quantity: 3
unit_price: 500
order_status: Completed
```

**Expected output:**

The cleaned record should contain:

```text
total_amount: 1500.00
```

The amount should be included in total completed revenue in `summary_report.txt`.

**Reason:**

Total amount is calculated as:

```text
quantity * unit_price
```

Completed orders are included in completed revenue.

---

## Test Case 15: Non-Completed Order Revenue

**Input condition:**

A valid order has:

```text
quantity: 2
unit_price: 1000
order_status: Pending
```

**Expected output:**

The record is saved in `outputs/cleaned_orders.csv`.

The record should have:

```text
total_amount: 2000.00
```

But it should not be included in total revenue from completed orders.

**Reason:**

The order is valid, but only completed orders are counted in completed revenue.

---

## Test Case 16: Multiple Rejection Reasons

**Input condition:**

A record contains more than one issue.

```text
customer_name:
quantity: -2
payment_method: Bitcoin
order_date: 01-10-2024
```

**Expected output:**

The record is saved in `outputs/rejected_records.csv` with multiple reasons:

```text
Missing customer name; Invalid quantity; Invalid payment method; Invalid date format
```

**Reason:**

If a row has multiple issues, all major rejection reasons should be recorded clearly.

---

## Test Case 17: Top 3 Customers by Spend

**Input condition:**

The cleaned completed orders contain several customers with different total spending amounts.

**Expected output:**

The `summary_report.txt` file displays the top 3 customers by total completed order spend.

**Reason:**

The analyzer groups completed orders by customer and sorts customers by total spending.

---

## Test Case 18: Rejected Records Count by Reason

**Input condition:**

The rejected records contain different rejection reasons, including some repeated reasons.

**Expected output:**

The `summary_report.txt` file shows the count of rejected records by rejection reason.

Example:

```text
Invalid quantity: 2
Invalid payment method: 1
Duplicate order ID: 1
```

**Reason:**

The analyzer counts each rejection reason separately so the business can understand the most common data quality issues.
