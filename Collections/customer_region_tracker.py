def get_unique_sorted_regions(regions):
    return sorted(set(regions))


customer_regions = ["APAC", "EMEA", "AMER", "APAC"]
print(get_unique_sorted_regions(customer_regions))
