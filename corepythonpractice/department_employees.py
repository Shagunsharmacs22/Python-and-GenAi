departments = {
    "HR": {
        "employees": ["Anita", "Suresh"],
    },
    "IT": {
        "employees": ["Rahul", "Neha", "Vikram"],
    },
    "Finance": {
        "employees": ["Priya", "Arjun"],
    },
}

department_name = input("Enter department name: ")
department = departments.get(department_name)

if department:
    print(f"Employees in {department_name}:")
    for employee in department["employees"]:
        print(employee)
else:
    print("Department not found.")
