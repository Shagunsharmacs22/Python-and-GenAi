class Product:
    def __init__(self, name, stock, price=0):
        self.name = name
        self.price = price
        self.stock = stock

    def add_stock(self, quantity):
        self.stock += quantity

    def sell(self, quantity):
        if quantity <= self.stock:
            self.stock -= quantity
        else:
            print("Not enough stock available.")


def main():
    product = Product("Laptop", 5)
    product.sell(2)
    print(product.stock)


if __name__ == "__main__":
    main()
