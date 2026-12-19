class BankAccount:
    interest_rate = 0.02

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Error: Deposit amount must be positive.")
        else:
            self.balance += amount
            print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            return False

        elif amount <= self.balance:
            self.balance -= amount
            return True

        else:
            return False

    def apply_interest(self):
        self.balance += self.balance * BankAccount.interest_rate


my_account = BankAccount("Fatima", 1000)
my_account.deposit(500)
result = my_account.withdraw(2000)

print("Withdrawal successful:", result)

my_account.apply_interest()

print("Account owner:", my_account.owner)
print("Final balance:", my_account.balance)
