from account import BankAccount


class SavingsAccount(BankAccount):
    def __init__(self, name, balance, pin):
        super().__init__(name, balance, pin)
        self.interest_rate = 4

    def calculate_interest(self):
        interest = self.get_balance() * self.interest_rate / 100
        print("Interest:", interest)

    def show_details(self):
        super().show_details()
        print("Account Type: Savings")
        print("Interest Rate:", self.interest_rate, "%")
