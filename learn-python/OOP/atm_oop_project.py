# =========================
# FILE HANDLING FUNCTIONS
# =========================

def load_balance():
    try:
        with open("balance.txt", "r") as f:
            return int(f.read())
    except FileNotFoundError:
        return 1000  # default balance


def save_balance(balance):
    with open("balance.txt", "w") as f:
        f.write(str(balance))


# =========================
# LOGIN CLASS
# =========================

class Login:
    def __init__(self, username, password):
        self.__username = username
        self.__password = password

    def authenticate(self, user, pwd):
        return user == self.__username and pwd == self.__password


# =========================
# ACCOUNT BASE CLASS
# =========================

class Account:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            save_balance(self.__balance)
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
            save_balance(self.__balance)
            print("Withdrawal successful")


# =========================
# SAVINGS ACCOUNT (INHERITANCE + POLYMORPHISM)
# =========================

class SavingsAccount(Account):
    def withdraw(self, amount):
        if amount > 5000:
            print("Savings account withdrawal limit is 5000")
        else:
            super().withdraw(amount)


# =========================
# ATM MENU FUNCTION
# =========================

def atm_menu(account):
    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        try:
            choice = int(input("Choose option: "))
        except ValueError:
            print("Please enter a valid number")
            continue

        if choice == 1:
            print("Balance:", account.get_balance())

        elif choice == 2:
            try:
                amount = int(input("Enter deposit amount: "))
                account.deposit(amount)
            except ValueError:
                print("Invalid amount")

        elif choice == 3:
            try:
                amount = int(input("Enter withdrawal amount: "))
                account.withdraw(amount)
            except ValueError:
                print("Invalid amount")

        elif choice == 4:
            print("Thank you. Goodbye!")
            break

        else:
            print("Invalid option")


# =========================
# MAIN PROGRAM
# =========================

login = Login("admin", "1234")

username = input("Username: ")
password = input("Password: ")

if login.authenticate(username, password):
    print("Login successful")

    balance = load_balance()
    account = SavingsAccount(balance)

    atm_menu(account)

else:
    print("Invalid credentials")
