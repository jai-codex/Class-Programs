from menu import show_menu
from account import Account
from file_manager import save_data, load_data
from statistics import show_statistics
from operations import deposit, withdraw, check_balance

accounts = []

while True:

    show_menu()

    choice = input("Enter Choice: ")

    if choice == "1":
        name = input("Name: ")
        phone_no = int(input("Phone No: "))
        balance = int(input("Balance: "))
        pin = int(input("PIN: "))

        account = Account(name, phone_no, int(balance), pin)
        accounts.append(account)
        print("Account Added Successfully!")
    elif choice == "2":
        if len(accounts) == 0:
            print("Empty!")
        else:
            for account in accounts:
                account.show_details()
    elif choice == "3":
        account_no = int(input("Account No: "))
        found = False
        for account in accounts:
            if account.get_account_no() == account_no:
                account.show_details()
                found = True
                break
        if not found:
            print("Account NOT Found!")
    elif choice == "4":
        deposit(accounts)        
    elif choice == "5":
        withdraw(accounts)  
    elif choice == "6":
        transfer_money(accounts)
    elif choice == "7":
        change_pin(accounts)
    elif choice == "8":
        check_balance(accounts)
    elif choice == "9":
        show_statistics(accounts)        
    elif choice == "10":
        save_data(accounts)
    elif choice == "11":
        accounts = load_data()    
    elif choice == "12":
        print("Thank You!")
        break
    else:
        print("INVALID INPUT!")
