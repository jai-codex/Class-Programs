from datetime import datetime

class Account:

    next_account_no = 1001

    def __init__(self, name, phone_no, balance, pin):
        self.name = name
        self.phone_no = phone_no
        self.__balance = balance
        self.__pin = pin
        self.created_at = datetime.now().strftime("%d-%m-%Y %H-%M-%S")
        self.__account_no = Account.next_account_no
        Account.next_account_no += 1

    def get_account_no(self):
        return self.__account_no

    def get_balance(self):
        return self.__balance

    def get_pin(self):
        return self.__pin

    def set_balance(self, balance):
        self.__balance = balance

    def set_pin(self, pin):
        self.__pin = pin

    def show_details(self):
        print("------ ACCOUNT DETAILS ------")
        print("Account NO:", self.get_account_no())
        print("Name:", self.name)
        print("Phone:", self.phone_no)
        print("Balance:", self.get_balance())
        print("Created At:", self.created_at)    

    def load_data(self, account_no, created_at):
        self.__account_no = account_no
        self.created_at = created_at