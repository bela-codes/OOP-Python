class BankAccount:
    def __init__(self, account_number, owner, balance=0.0):
        self.account_number = account_number
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be a positive amount!")
        else:
            self.__balance += amount
            print(f"{amount}$ depsoited successfully. New Balance: {self.__balance}$")

    def withdraw(self, amount):
        if amount <= 0:
            print(f"withdrawal amount must be a positive number!")
        elif amount > self.__balance:
            print("Insufficient balance!")
        else:
            self.__balance -= amount
            print(f"{amount}$ withdrawn succesfully. New balance: {self.__balance}$")

    def check_balance(self):
        print(f"Account Number: {self.account_number}")
        print(f"Account Owner: {self.owner}")
        print(f"Current Balance: {self.__balance}$")


account1 = BankAccount("163636", "Abel Tesfaye")
account1.deposit(1000)
account1.withdraw(500)
account1.check_balance()







# class BankAccount:
#     def __init__(self, account_number, owner, balance = 0.0):
#         self.account_number = account_number
#         self.owner = owner
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance += amount

#     def withdraw(self, amount):
#         self.balance -= amount

#     def check_balance(self):
#         print(f"Account Number: {self.account_number}")
#         print(f"Account Owner: {self.owner}")
#         print(f"Current Balance: {self.balance}$")

# account1 = BankAccount("163636", "Abel Tesfaye")
# account1.deposit(1000)
# account1.withdraw(500)
# account1.check_balance()

