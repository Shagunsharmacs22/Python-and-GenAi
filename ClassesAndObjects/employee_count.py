class Employee:
    count = 0

    def __init__(self, name):
        self.name = name
        Employee.count += 1


def main():
    employee1 = Employee("Alex")
    employee2 = Employee("Riya")
    print(Employee.count)


if __name__ == "__main__":
    main()
