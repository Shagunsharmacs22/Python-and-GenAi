employees = {
    101: {"name": "Riya", "salary": 50000},
    102: {"name": "Karan", "salary": 62000},
    103: {"name": "Meera", "salary": 58000},
}

employee_id = int(input("Enter employee ID: "))
employee = employees.get(employee_id)

if employee:
    print(f"Employee ID: {employee_id}")
    print(f"Name: {employee['name']}")
    print(f"Salary: {employee['salary']}")
else:
    print("Employee ID not found.")
