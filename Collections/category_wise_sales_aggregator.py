def calculate_category_sales(sales_data):
    totals = {}

    for category, amount in sales_data:
        totals[category] = totals.get(category, 0) + amount

    return totals


sales_data = [("Electronics", 1000), ("Furniture", 2000), ("Electronics", 1500)]
print(calculate_category_sales(sales_data))
