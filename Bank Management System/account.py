from datetime import datetime


class BankAccount:

    next_account_no = 1001

    def __init__(self, name, balance, pin):
        self.name = name
        self.__account_no = BankAccount.next_account_no
        BankAccount.next_account_no += 1
        self.__balance = balance
        self.__pin = pin
        self.status = "Active"
        self.created_at = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        self.transactions = []

    def get_account_no(self):
        return self.__account_no

    def get_pin(self):
        return self.__pin

    def get_balance(self):
        return self.__balance

    def set_balance(self, new_balance):
        self.__balance = new_balance

    def show_details(self):
        print("\n------------------------")
        print("Name:", self.name)
        print("Account No:", self.get_account_no())
        print("Balance:", self.get_balance())
        print("PIN:", self.get_pin())
        print("Status:", self.status)
        print("Created On:", self.created_at)
        print("------------------------")

    def deposit(self, amount):

        if amount <= 0:
            print("Invalid amount!")
            return

        if self.status != "Active":
            print("Account is blocked!")
            return

        self.set_balance(self.get_balance() + amount)
        print("Money deposited successfully!")
        time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.transactions.append(f"{time} | Deposited {amount}")

    def withdraw(self, amount):

        if amount <= 0:
            print("Invalid amount!")
            return

        if self.status != "Active":
            print("Account is blocked!")
            return

        if self.get_balance() < amount:
            print("Money withdrawn successfully!")
            return

        self.set_balance(self.get_balance() - amount)
        print("Money withdrawn successfully!")
        time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.transactions.append(f"{time} | Withdrawn {amount}")

    def show_transactions(self):
        if len(self.transactions) == 0:
            print("No transactions yet!")
        else:
            print("\nTransaction Histroy:")
            for transaction in self.transactions:
                print(transaction)

    def block_account(self):
        self.status = "Blocked"
        print("Account blocked successfully!")

    def activate_account(self):
        self.status = "Active"
        print("Account activated successfully!")
