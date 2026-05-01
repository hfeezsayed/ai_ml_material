class Login:
    def __init__(self, username, password):
        self.__username = username
        self.__password = password
        
    def authenticate(self, user, pwd):
        if user == self.__username and pwd == self.__password:
            return True
        return False
        
login = Login("admin", "1234")

u = input('Username: ')
p = input('Password: ')

if login.authenticate(u, p):
    print('Login Successful')
    
else:
    print('Invalid crdentials')
    
   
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

class SavingsAccount(Account):
    def withdraw(self, amount):
        if amount > 5000:
            print("Savings account withdrawal limit is 5000")
        else:
            super().withdraw(amount)
            
acc = SavingsAccount(10000)

acc.withdraw(6000)   # limit check
acc.withdraw(3000)   # allowed
print("Balance:", acc.get_balance())
