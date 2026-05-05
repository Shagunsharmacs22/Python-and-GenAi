class ExpenseTracker:
    def __init__(self):
        self.transactions = []

    def add_expense(self, amount):
        self.transactions.append(amount)

    def total_expense(self):
        return sum(self.transactions)


def main():
    tracker = ExpenseTracker()
    tracker.add_expense(200)
    tracker.add_expense(300)
    print(tracker.total_expense())


if __name__ == "__main__":
    main()
