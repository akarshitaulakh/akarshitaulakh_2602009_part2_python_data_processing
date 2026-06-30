import csv

RAW_ORDERS_FILEPATH = "data/raw_orders.csv"
PRODUCT_MASTER_FILEPATH = "data/product_master.csv"

def load_data():
    orders_data = __read_csv_file__(RAW_ORDERS_FILEPATH)
    products_data = __read_csv_file__(PRODUCT_MASTER_FILEPATH)
    return orders_data, products_data

def __read_csv_file__(filepath):
    rows = []
    with open(filepath, mode="r", newline="", encoding="utf-8") as csv_file:
        csv_reader = csv.DictReader(csv_file)
        for row in csv_reader:
            rows.append(row)
    return rows
