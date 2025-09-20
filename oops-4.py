# Encapsulation - Data hiding and access control

class BankAccount:
    def __init__(self, account_number, initial_balance=0):
        self.account_number = account_number    # Public
        self._balance = initial_balance         # Protected (convention)
        self.__pin = 1234                      # Private (name mangling)

    # Public method
    def get_balance(self):
        return self._balance

    # Public method with validation
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            return f"Deposited ${amount}. New balance: ${self._balance}"
        return "Invalid deposit amount"

    # Public method with validation
    def withdraw(self, amount, pin):
        if self.__validate_pin(pin):
            if 0 < amount <= self._balance:
                self._balance -= amount
                return f"Withdrew ${amount}. New balance: ${self._balance}"
            return "Insufficient funds or invalid amount"
        return "Invalid PIN"

    # Private method (name mangling with __)
    def __validate_pin(self, pin):
        return pin == self.__pin

    # Protected method (convention with _)
    def _calculate_interest(self):
        return self._balance * 0.05

    # Getter and Setter using @property
    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value >= 0:
            self._balance = value
        else:
            raise ValueError("Balance cannot be negative")

class SavingsAccount(BankAccount):
    def __init__(self, account_number, initial_balance=0):
        super().__init__(account_number, initial_balance)

    def add_interest(self):
        # Can access protected method from parent
        interest = self._calculate_interest()
        self._balance += interest
        return f"Interest added: ${interest}"

# Usage
account = BankAccount("12345", 1000)

# Public access
print(f"Account: {account.account_number}")
print(f"Balance: {account.get_balance()}")

# Using public methods
print(account.deposit(500))
print(account.withdraw(200, 1234))

# Protected access (works but shouldn't be used outside class)
print(f"Protected balance: {account._balance}")

# Private access (name mangling - not recommended)
# print(account.__pin)  # This would give AttributeError
print(f"Private pin accessed: {account._BankAccount__pin}")  # Works but bad practice

# Using property
account.balance = 2000  # Uses setter
print(f"Balance via property: {account.balance}")  # Uses getter

# Inheritance accessing protected members
savings = SavingsAccount("67890", 1000)
print(savings.add_interest())  # Uses protected method from parent

# Attempting invalid operations
try:
    account.balance = -100  # Should raise ValueError
except ValueError as e:
    print(f"Error: {e}")

print(account.withdraw(100, 9999))  # Wrong PIN
