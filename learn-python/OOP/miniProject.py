class Account:
    def __init__(self, balance):
        self.__balance = balance   # private variable
    def get_balance(self):
        return self.__balance
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit successful")
        else:
            print("Invalid deposit amount")
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            print("Withdrawal successful")
            
acc = Account(1000)

print("Balance:", acc.get_balance())

acc.deposit(500)
print("Balance:", acc.get_balance())

acc.withdraw(300)
print("Balance:", acc.get_balance())

# Balance: 1000
# Deposit successful
# Balance: 1500
# Withdrawal successful
# Balance: 1200
