def deposit(accounts):

    account_no = int(input("Enter Account Number: "))
    amount = int(input("Enter Amount: "))

    for account in accounts:
        if account.get_account_no() == account_no:
            account.set_balance(account.get_balance() + amount)
            print("Money Deposited Successfully!")
            return
    print("Account NOT Found!")        

def withdraw(accounts):

    account_no = int(input("Enter Account Number: "))
    pin = int(input("Enter PIN: "))
    amount = int(input("Enter Amount: "))

    for account in accounts:
        if account.get_account_no() == account_no:
            if account.get_pin() != pin:
              print("Incorrect PIN!")
              return
            if account.get_balance() < amount:
                print("Insufficient Balance!")
                return
    account.set_balance(account.get_balance() - amount)
    print("Money Withdrawn Successfully!")
    return

    print("Account NOT Found!")              

def check_balance(accounts):
    account_no = int(input("Enter Account Number: "))
    pin = int(input("Enter PIN: "))

    for account in accounts:
        if account.get_account_no() == account_no:
            if account.get_pin() != pin:
                print("Incorrect PIN!")
                return
            print("Current Balance:", account.get_balance())
            return

    print("Account NOT Found!")                                

def change_pin(accounts):
    account_no = int(input("Enter Account No: "))
    old_pin = int(input("Enter Current PIN: "))
    for account in accounts:
        if account.get_account_no() == account_no:
            if account.get_pin() != old_pin:
                print("Incorrect PIN!")
                return
            new_pin = int(input("Enter New PIN: "))
            account.set_pin(new_pin)

            print("PIN Changed Successfully!")
            return
    print("Account NOY=T Found!")

def transfer_money(accounts):
    sender_no = int(input("Enter Your Account Number: "))
    pin = int(input("Enter Your PIN: "))
    receiver_no = int(input("Enter Receiver Account Number: "))
    amount = int(input("Enter Amount: "))

    sender = None
    receiver = None

    for account in accounts:
        if account.get_account_no() == sender_no:
            sender = account

        if account.get_account_no() == receiver_no:
            receiver = account

    if sender is None:
        print("Sender Account NOT Found!")
        return

    if receiver is None:
        print("Receiver Account NOT Found!")
        return

    if sender.get_pin() != pin:
        print("Incorrect PIN!")
        return

    if sender.get_balance() < amount:
        print("Insufficient Balance!")
        return

    sender.set_balance(sender.get_balance() - amount)
    receiver.set_balance(receiver.get_balance() + amount)

    print("Money Transferred Successfully!")
    
     

