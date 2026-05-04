transactions = [4500, 12000, 8900, 15000, 7600]

for amount in transactions:
    if amount > 10000:
        print(f"{amount}: Manager Approval Required")
    else:
        print(f"{amount}: Approved")
