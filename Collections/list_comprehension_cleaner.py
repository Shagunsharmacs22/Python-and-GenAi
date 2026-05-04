def remove_empty_entries(entries):
    return [entry for entry in entries if entry not in ("", None)]


customer_data = ["Alex", "", "John", None, "Riya"]
print(remove_empty_entries(customer_data))
