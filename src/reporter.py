import csv

def save_cleaned_orders(cleaned_orders, filepath):
    fieldnames = [
        "order_id",
        "customer_id",
        "customer_name",
        "city",
        "product_id",
        "product_name",
        "category",
        "quantity",
        "unit_price",
        "total_amount",
        "order_status",
        "payment_method",
        "order_date"
    ]

    with open(filepath, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(cleaned_orders)


def save_rejected_records(rejected_orders, filepath):
    fieldnames = [
        "order_id",
        "customer_id",
        "customer_name",
        "city",
        "product_id",
        "product_name",
        "category",
        "quantity",
        "unit_price",
        "total_amount",
        "order_status",
        "payment_method",
        "order_date",
        "rejection_reasons"
    ]

    with open(filepath, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(rejected_orders)


def save_summary_report(summary, filepath):
    with open(filepath, mode="w", encoding="utf-8") as file:
        file.write("BUSINESS ORDER DATA SUMMARY REPORT\n")
        file.write("==================================\n\n")

        file.write("Total raw records: " + str(summary["total_raw_records"]) + "\n")
        file.write("Total cleaned records: " + str(summary["total_cleaned_records"]) + "\n")
        file.write("Total rejected records: " + str(summary["total_rejected_records"]) + "\n")
        file.write("Total revenue from completed orders: ")
        file.write("{:.2f}".format(summary["total_completed_revenue"]) + "\n\n")

        file.write("Revenue by Category\n")
        file.write("-------------------\n")
        for category, revenue in summary["revenue_by_category"].items():
            file.write(category + ": " + "{:.2f}".format(revenue) + "\n")

        file.write("\nRevenue by City\n")
        file.write("---------------\n")
        for city, revenue in summary["revenue_by_city"].items():
            file.write(city + ": " + "{:.2f}".format(revenue) + "\n")

        file.write("\nNumber of Orders by Payment Method\n")
        file.write("----------------------------------\n")
        for payment_method, count in summary["orders_by_payment_method"].items():
            file.write(payment_method + ": " + str(count) + "\n")

        file.write("\nTop 3 Customers by Total Spend\n")
        file.write("------------------------------\n")
        for customer in summary["top_3_customers"]:
            file.write(customer[0] + ": " + "{:.2f}".format(customer[1]) + "\n")

        file.write("\nProduct with Highest Quantity Sold\n")
        file.write("----------------------------------\n")
        file.write(summary["highest_quantity_product"][0])
        file.write(": ")
        file.write(str(summary["highest_quantity_product"][1]))
        file.write(" units\n")

        file.write("\nCategory with Highest Revenue\n")
        file.write("-----------------------------\n")
        file.write(summary["highest_revenue_category"][0])
        file.write(": ")
        file.write("{:.2f}".format(summary["highest_revenue_category"][1]))
        file.write("\n")

        file.write("\nCount of Rejected Records by Rejection Reason\n")
        file.write("---------------------------------------------\n")
        for reason, count in summary["rejection_reason_counts"].items():
            file.write(reason + ": " + str(count) + "\n")

        file.write("\nBusiness Insights\n")
        file.write("-----------------\n")
        for insight in summary["business_insights"]:
            file.write("- " + insight + "\n")
