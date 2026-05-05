class Account:
    def __init__(self, holder_name, balance):
        self.holder_name = holder_name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Insufficient balance.")


class SavingsAccount(Account):
    def __init__(self, holder_name, balance, interest_rate=0.05):
        super().__init__(holder_name, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        self.balance += self.balance * self.interest_rate


def main():
    savings = SavingsAccount("Alex", 10000)
    savings.deposit(5000)
    savings.add_interest()
    print(savings.balance)


if __name__ == "__main__":
    main()
