"""
Topic: Instance vs Class Attributes, and Methods
------------------------------------------------
What is it?   Instance attribute -> different for each object (self.balance)
              Class attribute    -> shared by ALL objects (bank_name)
Why need it?  To decide which data is personal and which is shared.
Real world:   A Model class could share  framework = "pytorch"  but have its own weights.

Run me:  python 02_attributes_and_methods.py
"""

class BankAccount:
    bank_name = "Python Bank"          # class attribute (shared)
    total_accounts = 0

    def __init__(self, owner, balance=0):
        self.owner = owner             # instance attributes (personal)
        self.balance = balance
        BankAccount.total_accounts += 1

    def deposit(self, amount):
        self.balance += amount
        print(f"{self.owner} deposited {amount}. Balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print(f"Sorry {self.owner}, not enough money.")
            return
        self.balance -= amount
        print(f"{self.owner} withdrew {amount}. Balance: {self.balance}")

    # A class method works with the CLASS, not one object
    @classmethod
    def how_many(cls):
        return f"{cls.bank_name} has {cls.total_accounts} accounts."

    # A static method is just a helper function placed inside the class
    @staticmethod
    def is_valid_amount(amount):
        return amount > 0


asha = BankAccount("Asha", 1000)
ravi = BankAccount("Ravi")

asha.deposit(500)
asha.withdraw(2000)
ravi.deposit(300)

print("Bank:", asha.bank_name, "/", ravi.bank_name)   # same for both
print(BankAccount.how_many())
print("Is -5 valid?", BankAccount.is_valid_amount(-5))
