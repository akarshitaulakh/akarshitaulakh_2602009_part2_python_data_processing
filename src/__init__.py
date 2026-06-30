from src.loader import load_data
from src.cleaner import clean_orders_data, filter_invalid_data
from src.analyzer import create_summary
from src.reporter import save_cleaned_orders, save_rejected_records, save_summary_report

def load():
    print("-------------------------------------------------")
    print("Starting Python data processing pipeline")
    print("-------------------------------------------------")

    print("1: Loading data")
    orders_data, products_data = load_data()
    print("Raw order records loaded:", len(orders_data))
    print("Product records loaded:", len(products_data))

    print("-------------------------------------------------")

    print("2: Cleaning and validating orders")
    cleaned_data = clean_orders_data(orders_data, products_data)
    valid_orders, rejected_orders = filter_invalid_data(cleaned_data)
    print("Cleaned records:", len(valid_orders))
    print("Rejected records:", len(rejected_orders))

    print("-------------------------------------------------")

    print("3: Creating business summary")
    summary = create_summary(orders_data, valid_orders, rejected_orders)
    print("Business summary created")

    print("-------------------------------------------------")

    print("4: Saving output files")
    print("Cleaned orders saved to outputs/cleaned_orders.csv")
    save_cleaned_orders(valid_orders, "outputs/cleaned_orders.csv")

    print("Rejected records saved to outputs/rejected_records.csv")
    save_rejected_records(rejected_orders, "outputs/rejected_records.csv")

    print("Summary report saved to outputs/summary_report.txt")
    save_summary_report(summary, "outputs/summary_report.txt")

    print("-------------------------------------------------")

    print("Pipeline finished successfully.")
    return 0
