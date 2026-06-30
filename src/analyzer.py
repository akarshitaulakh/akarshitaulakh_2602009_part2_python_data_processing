def create_summary(raw_orders, cleaned_orders, rejected_orders):
    summary = {}

    summary["total_raw_records"] = len(raw_orders)
    summary["total_cleaned_records"] = len(cleaned_orders)
    summary["total_rejected_records"] = len(rejected_orders)

    summary["total_completed_revenue"] = __calculate_total_completed_revenue__(cleaned_orders)
    summary["revenue_by_category"] = __calculate_revenue_by_category__(cleaned_orders)
    summary["revenue_by_city"] = __calculate_revenue_by_city__(cleaned_orders)
    summary["orders_by_payment_method"] = __count_orders_by_payment_method__(cleaned_orders)
    summary["top_3_customers"] = __find_top_3_customers__(cleaned_orders)
    summary["highest_quantity_product"] = __find_highest_quantity_product__(cleaned_orders)
    summary["highest_revenue_category"] = __find_highest_revenue_category__(summary["revenue_by_category"])
    summary["rejection_reason_counts"] = __count_rejection_reasons__(rejected_orders)
    summary["business_insights"] = __create_business_insights__(summary)

    return summary

def __calculate_total_completed_revenue__(cleaned_orders):
    total_revenue = 0
    for order in cleaned_orders:
        if order["order_status"] == "Completed":
            total_revenue = total_revenue + float(order["total_amount"])
    return total_revenue

def __calculate_revenue_by_category__(cleaned_orders):
    revenue_by_category = {}

    for order in cleaned_orders:
        if order["order_status"] == "Completed":
            category = order["category"]
            total_amount = float(order["total_amount"])

            if category not in revenue_by_category:
                revenue_by_category[category] = 0

            revenue_by_category[category] = revenue_by_category[category] + total_amount

    return revenue_by_category

def __calculate_revenue_by_city__(cleaned_orders):
    revenue_by_city = {}

    for order in cleaned_orders:
        if order["order_status"] == "Completed":
            city = order["city"]
            total_amount = float(order["total_amount"])

            if city not in revenue_by_city:
                revenue_by_city[city] = 0

            revenue_by_city[city] = revenue_by_city[city] + total_amount

    return revenue_by_city

def __count_orders_by_payment_method__(cleaned_orders):
    orders_by_payment_method = {}

    for order in cleaned_orders:
        payment_method = order["payment_method"]

        if payment_method not in orders_by_payment_method:
            orders_by_payment_method[payment_method] = 0

        orders_by_payment_method[payment_method] = orders_by_payment_method[payment_method] + 1

    return orders_by_payment_method

def __find_top_3_customers__(cleaned_orders):
    customer_spending = {}

    for order in cleaned_orders:
        if order["order_status"] == "Completed":
            customer_name = order["customer_name"]
            total_amount = float(order["total_amount"])

            if customer_name not in customer_spending:
                customer_spending[customer_name] = 0

            customer_spending[customer_name] = customer_spending[customer_name] + total_amount

    customer_list = []

    for customer_name, total_spend in customer_spending.items():
        customer_list.append([customer_name, total_spend])

    customer_list.sort(key=lambda item: item[1], reverse=True)

    return customer_list[:3]

def __find_highest_quantity_product__(cleaned_orders):
    product_quantities = {}

    for order in cleaned_orders:
        product_name = order["product_name"]
        quantity = int(order["quantity"])

        if product_name not in product_quantities:
            product_quantities[product_name] = 0

        product_quantities[product_name] = product_quantities[product_name] + quantity

    highest_product = ""
    highest_quantity = 0

    for product_name, quantity in product_quantities.items():
        if quantity > highest_quantity:
            highest_product = product_name
            highest_quantity = quantity

    return [highest_product, highest_quantity]

def __find_highest_revenue_category__(revenue_by_category):
    highest_category = ""
    highest_revenue = 0

    for category, revenue in revenue_by_category.items():
        if revenue > highest_revenue:
            highest_category = category
            highest_revenue = revenue

    return [highest_category, highest_revenue]

def __count_rejection_reasons__(rejected_orders):
    rejection_reason_counts = {}

    for order in rejected_orders:
        reasons = order["rejection_reasons"].split("; ")

        for reason in reasons:
            if reason not in rejection_reason_counts:
                rejection_reason_counts[reason] = 0

            rejection_reason_counts[reason] = rejection_reason_counts[reason] + 1

    return rejection_reason_counts

def __create_business_insights__(summary):
    insights = []

    highest_category = summary["highest_revenue_category"][0]
    highest_category_revenue = summary["highest_revenue_category"][1]

    highest_product = summary["highest_quantity_product"][0]
    highest_product_quantity = summary["highest_quantity_product"][1]

    total_rejected = summary["total_rejected_records"]
    total_raw = summary["total_raw_records"]

    insights.append(
        "The category with the highest revenue is "
        + highest_category
        + " with revenue of "
        + "{:.2f}".format(highest_category_revenue)
        + "."
    )

    insights.append(
        "The product with the highest quantity sold is "
        + highest_product
        + " with "
        + str(highest_product_quantity)
        + " units sold."
    )

    insights.append(
        str(total_rejected)
        + " out of "
        + str(total_raw)
        + " raw records were rejected because of data quality issues."
    )

    return insights
