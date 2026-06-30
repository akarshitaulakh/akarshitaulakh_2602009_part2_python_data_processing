from datetime import datetime

VALID_CITIES = ["Bengaluru", "Mumbai", "Kolkata", "Chennai", "Delhi", "Hyderabad", "Pune", "Ahmedabad", "Jaipur", "Lucknow", "Kochi", "Kanpur", "Hyderabad", "Nagpur", "Indore", "Bhopal", "Patna", "Vadodara", "Surat", "Coimbatore"]
VALID_ORDER_STATUSES = ["pending", "shipped", "delivered", "cancelled", "returned", "completed"]
VALID_PAYMENT_METHODS = ["credit card", "debit card", "upi", "net banking", "cash on delivery"]

def clean_orders_data(orders_data, products_data):
    cleaned_orders = []
    used_order_ids = []

    for order in orders_data:
        cleaned_order = {}
        rejection_reasons = []

        # Clean basic text fields by removing extra spaces
        order_id = order["order_id"].strip()
        customer_id = order["customer_id"].strip()
        customer_name = order["customer_name"].strip().title()
        city = order["city"].strip().title()
        product_id = order["product_id"].strip().upper()
        quantity = order["quantity"].strip()
        unit_price = order["unit_price"].strip()
        order_status = order["order_status"].strip().lower()
        payment_method = order["payment_method"].strip().lower()
        order_date = order["order_date"].strip()

        # Check duplicate order ID
        if order_id in used_order_ids:
            rejection_reasons.append("Duplicate order ID")
        else:
            used_order_ids.append(order_id)

        # Check customer name
        if customer_name == "":
            rejection_reasons.append("Missing customer name")

        # Check city
        if city == "":
            rejection_reasons.append("Missing city")
        elif city not in VALID_CITIES:
            rejection_reasons.append("Unknown city")

        # Check order status
        if order_status not in VALID_ORDER_STATUSES:
            rejection_reasons.append("Invalid order status")
        else:
            order_status = order_status.title()

        # Check payment method
        if payment_method not in VALID_PAYMENT_METHODS:
            rejection_reasons.append("Invalid payment method")
        else:
            payment_method = payment_method.title()

        # Check order date
        try:
            datetime.strptime(order_date, "%Y-%m-%d")
        except ValueError:
            try:
              datetime.strptime(order_date, "%d/%m/%Y")
            except ValueError:
              rejection_reasons.append("Invalid date format")

        # Find product in product master
        product_found = False
        product_name = ""
        category = ""
        standard_price = 0

        for product in products_data:
            if product_id == product["product_id"].strip().upper():
                product_found = True
                product_name = product["product_name"].strip().title()
                category = product["category"].strip().title()
                standard_price = float(product["standard_price"].strip())

        if product_found == False:
            rejection_reasons.append("Product ID not found")

        # Check quantity
        try:
            quantity_number = int(quantity)

            if quantity_number <= 0:
                rejection_reasons.append("Invalid quantity")
        except ValueError:
            quantity_number = 0
            rejection_reasons.append("Invalid quantity")

        # Check unit price
        try:
            unit_price_number = float(unit_price)

            if product_found == True and unit_price_number != standard_price:
                rejection_reasons.append("Unit price mismatch")
        except ValueError:
            unit_price_number = 0
            rejection_reasons.append("Invalid unit price")

        # Calculate total amount only when the row has no problems
        if len(rejection_reasons) == 0:
            total_amount = quantity_number * unit_price_number
        else:
            total_amount = 0

        cleaned_order["order_id"] = order_id
        cleaned_order["customer_id"] = customer_id
        cleaned_order["customer_name"] = customer_name
        cleaned_order["city"] = city
        cleaned_order["product_id"] = product_id
        cleaned_order["product_name"] = product_name
        cleaned_order["category"] = category
        cleaned_order["quantity"] = quantity
        cleaned_order["unit_price"] = "{:.2f}".format(unit_price_number)
        cleaned_order["total_amount"] = "{:.2f}".format(total_amount)
        cleaned_order["order_status"] = order_status
        cleaned_order["payment_method"] = payment_method
        cleaned_order["order_date"] = order_date
        cleaned_order["rejection_reasons"] = "; ".join(rejection_reasons)

        cleaned_orders.append(cleaned_order)

    return cleaned_orders

def filter_invalid_data(cleaned_orders):
    valid_orders = []
    rejected_orders = []

    for order in cleaned_orders:
        if order["rejection_reasons"] == "":
            valid_order = order
            del valid_order["rejection_reasons"]
            valid_orders.append(valid_order)
        else:
            rejected_orders.append(order)

    return valid_orders, rejected_orders
