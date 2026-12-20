
# Name: Rohit Kerketta
# ERP No.: RU-25-11199
# Unit: 3
# Question Number: 3.1
# Program: Multi-Account Banking System

class BankAccount:
    def __init__(self, account_number, holder_name, balance):
        self.account_number = account_number
        self.holder_name = holder_name
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited successfully.")
        else:
            print("Enter a valid amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a valid amount.")
        elif amount > self.__balance:
            print("Insufficient balance.")
        else:
            self.__balance -= amount
            print("Amount withdrawn successfully.")

    def get_balance(self):
        return self.__balance

    def display_details(self):
        print("\nAccount Number:", self.account_number)
        print("Account Holder:", self.holder_name)
        print("Balance:", self.__balance)


class SavingsAccount(BankAccount):
    def __init__(self, account_number, holder_name, balance, interest_rate):
        super().__init__(account_number, holder_name, balance)
        self.interest_rate = interest_rate

    def calculate_interest(self):
        interest = self.get_balance() * self.interest_rate / 100
        print("Interest Amount:", interest)


class CurrentAccount(BankAccount):
    def __init__(self, account_number, holder_name, balance, overdraft_limit):
        super().__init__(account_number, holder_name, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a valid amount.")
        elif amount > self.get_balance() + self.overdraft_limit:
            print("Overdraft limit exceeded.")
        else:
            new_balance = self.get_balance() - amount
            if new_balance < 0:
                print("Withdrawal completed using overdraft.")
                print("Remaining overdraft:", abs(new_balance))
            else:
                print("Amount withdrawn successfully.")

            # Update balance through the parent class method
            self._BankAccount__balance = new_balance


accounts = []

while True:
    print("\n===== BANKING SYSTEM =====")
    print("1. Create Savings Account")
    print("2. Create Current Account")
    print("3. Deposit")
    print("4. Withdraw")
    print("5. Display Account Details")
    print("6. Calculate Savings Interest")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        account_number = input("Enter account number: ")
        holder_name = input("Enter holder name: ")
        balance = float(input("Enter opening balance: "))
        interest_rate = float(input("Enter interest rate: "))

        account = SavingsAccount(
            account_number, holder_name, balance, interest_rate
        )
        accounts.append(account)
        print("Savings account created.")

    elif choice == "2":
        account_number = input("Enter account number: ")
        holder_name = input("Enter holder name: ")
        balance = float(input("Enter opening balance: "))
        overdraft_limit = float(input("Enter overdraft limit: "))

        account = CurrentAccount(
            account_number, holder_name, balance, overdraft_limit
        )
        accounts.append(account)
        print("Current account created.")

    elif choice in ("3", "4", "5", "6"):
        account_number = input("Enter account number: ")

        selected_account = None
        for account in accounts:
            if account.account_number == account_number:
                selected_account = account
                break

        if selected_account is None:
            print("Account not found.")
            continue

        if choice == "3":
            amount = float(input("Enter deposit amount: "))
            selected_account.deposit(amount)

        elif choice == "4":
            amount = float(input("Enter withdrawal amount: "))
            selected_account.withdraw(amount)

        elif choice == "5":
            selected_account.display_details()

        elif choice == "6":
            if isinstance(selected_account, SavingsAccount):
                selected_account.calculate_interest()
            else:
                print("Interest calculation is only for savings accounts.")

    elif choice == "7":
        print("Thank you for using the banking system.")
        break

    else:
        print("Invalid choice.")
