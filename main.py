class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount


class BankFacade:
    def __init__(self):
        self.account = BankAccount()

    def deposit(self, amount):
        self.account.deposit(amount)

    def withdraw(self, amount):
        self.account.withdraw(amount)

    def get_balance(self):
        return self.account.balance


class User:
    def __init__(self, facade):
        self.facade = facade

    def deposit(self, amount):
        self.facade.deposit(amount)

    def withdraw(self, amount):
        self.facade.withdraw(amount)

    def get_balance(self):
        return self.facade.get_balance()


facade = BankFacade()
user = User(facade)

user.deposit(1000)
print(user.get_balance())  # 1000

user.withdraw(500)
print(user.get_balance())  # 500
