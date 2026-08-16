def deposit_money(accounts):

    account_no = int(input("Enter Account No: "))

    found = False

    for account in accounts:

        if account.get_account_no() == account_no:

            amount = int(input("Enter Amount: "))
            account.deposit(amount)

            found = True
            break

    if not found:
        print("Account not found!")


def withdraw_money(accounts):

    account_no = int(input("Enter Account No: "))

    found = False

    for account in accounts:

        if account.get_account_no() == account_no:

            amount = int(input("Enter Amount: "))
            pin = input("Enter PIN: ")

            if account.get_pin() == pin:

                account.withdraw(amount)

            else:

                print("Incorrect PIN!")

            found = True
            break

    if not found:
        print("Account not found!")
