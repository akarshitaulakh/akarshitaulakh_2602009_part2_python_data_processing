# PART 3: Spreadsheet Data Cleaning, Pivot Analysis, and Dashboard

**Student Name:** Akarshit Aulakh  
**Student ID:** 2602009

---

# Problem Summary

The objective of this project is to clean, analyze, and visualize business datasets using spreadsheet tools to help stakeholders understand revenue performance, customer behavior, product performance, and operational efficiency.

---

# Dataset Overview

Three datasets were provided:

1. **customers_raw.xlsx**
2. **orders_raw.xlsx**
3. **products_raw.xlsx**

## 1. Customers Dataset

| Column | Description |
|---------|-------------|
| customer_id | Unique customer identifier (e.g., CUST001) |
| customer_name | Customer's full name |
| city | Customer's city |
| region | North, South, East, or West |
| segment | Standard, Premium, or Enterprise |
| signup_date | Date the customer signed up |
| email | Registered email address |
| phone | Contact number |

---

## 2. Orders Dataset

| Column | Description |
|---------|-------------|
| order_id | Unique order identifier (e.g., ORD0001) |
| customer_id | Foreign key referencing Customers |
| product_id | Foreign key referencing Products |
| order_date | Date of the order |
| quantity | Quantity purchased |
| unit_price | Selling price charged for the order |
| order_status | Completed, Cancelled, Returned, or Pending |
| payment_method | COD, UPI, Credit Card, Debit Card, Net Banking, or Wallet |
| delivery_city | Delivery destination |

---

## 3. Products Dataset

| Column | Description |
|---------|-------------|
| product_id | Unique product identifier (e.g., P001) |
| product_name | Product name |
| category | Electronics, Furniture, Office Supplies, etc. |
| unit_price | Selling price |
| cost_price | Cost price |

---

# Relationship Between the Datasets

The **Orders** table serves as the primary table.

- Each order references a customer through **customer_id**.
- Each order references a product through **product_id**.
- The **Customers** and **Products** tables act as lookup tables for the Orders dataset.

---

# Raw Data Issues Identified

The following data quality issues were identified during the initial inspection:

1. Duplicate unique IDs
2. Missing values
3. Outliers
4. Inconsistent date formats
5. Inconsistent city names
6. Inconsistent region names
7. Inconsistent order status values
8. Inconsistent payment methods
9. Inconsistent product categories
10. Capitalization errors
11. Invalid or incorrect values

---

# Data Cleaning Approach

## 1. Identity and Referential Integrity

- Each **customer_id**, **order_id**, and **product_id** must be unique. Duplicate IDs were corrected by assigning new unique identifiers while maintaining data integrity.
- Every order must reference an existing **customer_id** and **product_id**. Therefore, orders referencing invalid IDs (e.g., `CUST999` or `P999`) were removed.

---

## 2. Data Standardization

### Date Format

- All dates were standardized to the **YYYY-MM-DD** format.
- Invalid dates (e.g., `31/02/2024`) were removed and Invalid formats were corrected wherever possible.

### City Names

City names were standardized using commonly accepted spellings.

Examples:

- bangalore → Bengaluru
- bombay → Mumbai
- Hyd → Hyderabad

### Region

Regions were standardized to one of the following values:

- North
- South
- East
- West

Examples:

- south zone → South
- W → West

### Customer Segment

Customer segments were standardized to:

- Standard
- Premium
- Enterprise

Example:

- ENTERPRISE → Enterprise

### Order Status

Order status values were standardized to:

- Completed
- Cancelled
- Returned
- Pending

Examples:

- Delivered → Completed
- Done → Completed
- Return → Returned

### Payment Method

Accepted payment methods:

- COD
- UPI
- Credit Card
- Debit Card
- Net Banking
- Wallet

Orders containing unsupported payment methods (e.g., Bitcoin) were removed.

### Email Validation

- Email addresses were validated against the standard `name@example.com` format.
- Missing or invalid email addresses were corrected wherever possible.

---

## 3. Data Validation

### Quantity

- Quantity must be a positive whole number greater than zero.
- Negative values and text values (e.g., "two") were corrected.
- Extreme outliers (e.g., quantity = 1000) were removed.

### Unit Price

The **Products** table was treated as the source of truth.

- Incorrect or negative prices were corrected.
- Comma-formatted values (e.g., `1,299`) were converted into numeric values.
- Corresponding values in the Orders table were updated accordingly.

---

# Calculated Fields

The following calculated fields were added:

| Metric | Formula |
|---------|---------|
| Total Revenue | Quantity × Unit Price |
| Estimated Cost | Quantity × Cost Price |
| Gross Profit | Total Revenue − Estimated Cost |
| Gross Profit (%) | (Gross Profit ÷ Total Revenue) × 100 |

---

# Pivot Table Analysis

## 1. Revenue Performance

### Which product categories generate the most revenue?

Furniture generated the highest revenue (**₹476,889**), followed by Electronics (**₹131,092**).

### Which categories are the most profitable?

All categories generated positive profits except **Office Supplies**, which incurred a loss of **₹9,346** despite generating positive revenue.

| Category | Gross Profit |
|-----------|-------------:|
| Furniture | ₹163,739 |
| Electronics | ₹56,282 |
| Office Supplies | -₹9,346 |

This indicates a pricing or cost issue within the Office Supplies category.

---

### Which regions generate the highest revenue?

| Region | Revenue |
|---------|--------:|
| South | ₹359,521 |
| West | ₹258,321 |

Together, South and West contribute approximately **84% of total revenue**, making them the primary revenue-generating regions.

---

### How does revenue change month by month?

- **Highest:** April (₹137,313)
- Followed by July and May
- **Lowest:** February (₹38,200)

This indicates strong seasonality in sales.

---

## 2. Customer Behaviour

### Which customer segment is the most valuable?

| Segment | Revenue |
|----------|--------:|
| Standard | ₹315,978 |
| Enterprise | ₹251,429 |
| Premium | ₹163,962 |

The Standard segment contributes the highest revenue.

---

### Who are the top customers?

| Customer | Revenue |
|-----------|--------:|
| Aniket Roy | ₹112,222 |
| Ritika Choudhury | ₹96,493 |

Together, these two customers contribute approximately **29% of total revenue**, indicating customer concentration risk.

---

### Which cities have the highest average order value?

| City | Average Order Value |
|------|--------------------:|
| Hyderabad | ₹10,519 |
| Kolkata | ₹10,511 |

These cities spend nearly twice the overall average order value of **₹5,541**.

---

### Which payment methods are most popular?

| Payment Method | Orders |
|----------------|-------:|
| Net Banking | 29 |
| UPI | 26 |
| Credit Card | 26 |

Net Banking is the most frequently used payment method, although customer preferences are relatively balanced.

---

## 3. Operational Performance

### How healthy is order fulfilment?

- Completed Orders: **89**
- Cancelled Orders: **10**

Approximately **90%** of resolved orders were successfully completed.

---

### What is the impact of order cancellations?

Cancelled orders resulted in approximately **₹56,921** in lost revenue, representing around **8% of booked sales**.

Reducing cancellations could significantly improve business performance.

---

# Dashboard Overview

| Dashboard Component | Chart Type | Key Insight |
|--------------------|------------|-------------|
| Revenue by Category | Bar Chart | Furniture generates the highest revenue. |
| Revenue by Region | Bar Chart | South contributes the highest regional revenue. |
| Monthly Revenue Trend | Line Chart | April recorded the highest monthly revenue. |
| Order Status Distribution | Pie Chart | Completed orders account for approximately 70% of all orders. |
| Top 10 Customers | Bar Chart | Aniket Roy and Ritika Choudhury are the highest revenue-generating customers. |
| Payment Method Distribution | Bar Chart | Net Banking is the most frequently used payment method. |

---

# Business Insights

## 1. Revenue Concentration

Furniture contributes approximately **65% of total revenue**, while the South and West regions together account for approximately **84%**.

Although this is currently a strength, it also creates a dependency risk.

---

## 2. Revenue Does Not Always Mean Profit

Office Supplies generated positive revenue but recorded a loss of **₹9,346**.

This suggests that pricing, discounts, or procurement costs should be reviewed.

---

## 3. Customer Concentration Risk

The top two customers contribute approximately **29% of total revenue**.

Losing either customer would have a significant impact on overall sales.

---

## 4. Regional Spending Differences

Customers in Hyderabad and Kolkata spend nearly twice the average order value, whereas Delhi records one of the lowest average order values (₹2,191).

This highlights opportunities for targeted regional marketing strategies.

---

## 5. Revenue Loss Due to Cancellations

Cancelled orders resulted in approximately **₹56,921** in lost revenue (around **8% of booked sales**).

Reducing cancellations would directly improve overall revenue.

---

## 6. Seasonal Sales Pattern

Revenue peaks in **April (₹137,313)** and reaches its lowest point in **February (₹38,200)**, representing a difference of more than **3.5×**.

Seasonal planning and promotional campaigns should account for this trend.

---

## 7. Payment Method Preferences

No single payment method dominates customer transactions.

Net Banking leads with **29 orders**, while UPI and Credit Card closely follow with **26 orders each**, indicating diverse customer payment preferences.

---

# Conclusion

The datasets were successfully cleaned by removing inconsistencies, correcting invalid values, standardizing formats, and validating relationships across all three tables.

Using Pivot Tables, Pivot Charts, calculated fields, and dashboard visualizations, key business metrics relating to revenue, profitability, customer behavior, and operational performance were analyzed.

The analysis highlights strong revenue concentration, identifies profitability concerns within Office Supplies, reveals customer concentration risk, and uncovers seasonal sales trends. These findings provide actionable insights that can support data-driven business decisions and improve future operational performance.