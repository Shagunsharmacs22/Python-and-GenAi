class Invoice:
    def __init__(self, client_name, amount):
        self.client_name = client_name
        self.amount = amount

    def generate_invoice(self):
        return f"Invoice for {self.client_name} | Amount: {self.amount}"


def main():
    invoice = Invoice("Riya", 5000)
    print(invoice.generate_invoice())


if __name__ == "__main__":
    main()
