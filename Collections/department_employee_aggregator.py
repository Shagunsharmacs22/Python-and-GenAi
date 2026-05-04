from collections import defaultdict


def group_employees_by_department(employee_data):
    department_groups = defaultdict(list)

    for department, employee_name in employee_data:
        department_groups[department].append(employee_name)

    return dict(department_groups)


employee_data = [("IT", "Alex"), ("HR", "Riya"), ("IT", "John")]
print(group_employees_by_department(employee_data))
