monthly_revenue = {
    "Branch A": [12000, 13500, 12800, 14000],
    "Branch B": [15000, 14200, 13800, 14500],
    "Branch C": [11000, 11500, 12000, 11800],
}

branch_totals = {}
for branch, revenues in monthly_revenue.items():
    branch_totals[branch] = sum(revenues)

highest_branch = max(branch_totals, key=branch_totals.get)

print("Total revenue by branch:")
for branch, total in branch_totals.items():
    print(f"{branch}: {total}")

print(
    f"Branch with the highest total revenue: {highest_branch} "
    f"({branch_totals[highest_branch]})"
)
