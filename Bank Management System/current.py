from account import BankAccount


class CurrentAccount(BankAccount):
    def __init__(self, name, balance, pin):
        super().__init__(name, balance, pin)
        self.overdraft_limit = 5000

    def show_details(self):
        super().show_details()
        print("Account Type: Current")
        print("Overdraft Limit:", self.overdraft_limit)
