class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display(self):
        print(f"Brand: {self.brand}, Model: {self.model}")


def main():
    vehicle = Vehicle("Tesla", "Model 3")
    vehicle.display()


if __name__ == "__main__":
    main()
