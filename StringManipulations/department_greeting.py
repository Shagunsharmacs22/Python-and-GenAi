def generate_greeting(employee_name, department):
    return f"Welcome {employee_name} to the {department} department!"


employee_name = input("Employee Name: ")
department = input("Department: ")

print(generate_greeting(employee_name, department))
