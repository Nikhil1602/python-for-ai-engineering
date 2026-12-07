"""Solutions: OOP - Easy & Medium (Q1-Q6)"""

# Q1 + Q3
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def description(self):
        return f"{self.year} {self.brand} {self.model}"

    def __str__(self):
        return f"🚗 {self.description()}"

car1 = Car("Tata", "Nexon", 2024)
car2 = Car("Maruti", "Swift", 2022)
print(car1.description())
print(car2)

# Q2
class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1

    def reset(self):
        self.value = 0

c = Counter()
c.increment(); c.increment()
print("Counter:", c.value)
c.reset()
print("After reset:", c.value)

# Q4
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        self.balance += amount
        self.history.append(("deposit", amount))

    def withdraw(self, amount):
        if amount > self.balance:
            self.history.append(("failed withdraw", amount))
            print("Not enough balance!")
            return
        self.balance -= amount
        self.history.append(("withdraw", amount))

account = BankAccount("Asha", 1000)
account.deposit(500)
account.withdraw(2000)
account.withdraw(300)
print("Balance:", account.balance, "| History:", account.history)

# Q5
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def annual_salary(self):
        return super().annual_salary() + self.bonus

for person in [Employee("Ravi", 50000), Manager("Meera", 90000, 200000)]:
    print(person.name, "->", person.annual_salary())

# Q6
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius        # goes through the setter below

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Below absolute zero!")
        self._celsius = value

    @property
    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32

t = Temperature(25)
print("Fahrenheit:", t.fahrenheit)
try:
    t.celsius = -300
except ValueError as error:
    print("Error:", error)
