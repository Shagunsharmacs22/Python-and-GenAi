class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def total_salary(self):
        return self.salary + self.bonus


def main():
    manager = Manager("Riya", 60000, 10000)
    print(manager.total_salary())


if __name__ == "__main__":
    main()
