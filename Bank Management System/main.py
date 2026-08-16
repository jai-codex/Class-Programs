from menu import show_menu
from account import BankAccount
from transaction import deposit_money, withdraw_money
from file_manager import save_accounts, load_accounts
from savings import SavingsAccount
from current import CurrentAccount

accounts = []

while True:

    show_menu()

    choice = input("Enter Choice: ")

    if choice == "1":

        name = input("Enter Name: ")
        balance = int(input("Enter Opening Balance: "))
        pin = input("Create 4-digit PIN: ")

        print("\nAccount type: ")
        print("1. Savings Account")
        print("2. Current Account")

        account_type = input("Enter choice: ")

        if account_type == "1":
            account = SavingsAccount(name, balance, pin)
        elif account_type == "2":
            account = CurrentAccount(name, balance, pin)
        else:
            print("Invalid input!")
            continue

        accounts.append(account)
        print("Account created successfully!")

    elif choice == "2":

        if len(accounts) == 0:
            print("No accounts available!")

        else:

            for account in accounts:
                account.show_details()

    elif choice == "3":

        account_no = int(input("Enter Account No: "))

        found = False

        for account in accounts:

            if account.get_account_no() == account_no:

                account.show_details()
                found = True
                break

        if not found:
            print("Account not found!")

    elif choice == "4":

        deposit_money(accounts)

    elif choice == "5":

        withdraw_money(accounts)

    elif choice == "6":

        account_no = int(input("Enter Account No: "))

        found = False

        for account in accounts:

            if account.get_account_no() == account_no:

                account.show_transactions()

                found = True
                break

        if not found:

            print("No history available!")

    elif choice == "7":

        account_no = int(input("Enter Account No: "))

        found = False

        for account in accounts:

            if account.get_account_no() == account_no:

                accounts.remove(account)

                print("Account deleted successfully!")

                found = True
                break

        if not found:
            print("Account not found!")

    elif choice == "8":

        save_accounts(accounts)

    elif choice == "9":

        accounts = load_accounts()

    elif choice == "10":
        account_no = int(input("Enter Account No: "))
        found = False 
        for account in accounts:
            if account.get_account_no() == account_no:
                account.block_account()
                found = True
                break
        if not found:
            print("Account not found!")     

    elif choice == "11":
        account_no = int(input("Enter Account No: "))
        found = False
        for account in accounts:
            if account.get_account_no() == account_no:
                account.activate_account()
                found = True
                break
        if not found:
            print("Account not found!")    
    elif choice == "12":

        print("Thank you for using Bank Management System.")
        break

    else:

        print("Invalid choice!")
