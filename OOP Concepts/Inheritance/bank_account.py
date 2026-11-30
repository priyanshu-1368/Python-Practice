class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited: {amount}. New balance: {self.balance}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif self.balance >= amount:
            self.balance -= amount
            print(f"Withdrew: {amount}. Remaining balance: {self.balance}")
        else:
            print("Insufficient balance.")

    def show_balance(self):
        print(f"Current balance for {self.account_holder}: {self.balance}")


class SavingsAccount(BankAccount):
    def __init__(self, account_holder, balance, interest_rate):
        super().__init__(account_holder, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest_amount = self.balance * (self.interest_rate / 100)
        self.balance += interest_amount
        print(f"Added interest: {interest_amount}. New balance: {self.balance}")


account = SavingsAccount("Priyanshu", 100000, 2)
account.show_balance()
account.deposit(2500)
account.withdraw(4000)
account.withdraw(20000)
account.add_interest()
account.show_balance()

print("\n--- Another Account ---\n")

account = SavingsAccount("Aakash", 200000, 3)
account.show_balance()
account.deposit(2500)
account.withdraw(4000)
account.withdraw(20000)
account.add_interest()
account.show_balance()
