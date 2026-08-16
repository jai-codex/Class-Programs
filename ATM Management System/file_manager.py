from account import Account

def save_data(accounts):

    with open("Accounts.txt", "w") as file:
        for account in accounts:
            file.write(f"{account.get_account_no()}:{account.name}:{account.phone_no}:{account.get_balance()}:{account.get_pin()}:{account.created_at}\n")
    print("Accounts Saved Successfully!")

def load_data():

    accounts = []

    try:
        with open("Accounts.txt", "r") as file:
            for line in file:
                account_no, name, phone_no, balance, pin, created_at = line.strip().split(":")
                balance = int(balance)
                account = Account(name, phone_no, balance, pin)
                account.load_data(account_no, created_at)

                accounts.append(account)
        print("Accounts Loaded Successfully!")        
    except FileNotFoundError:
        print("Accounts.txt NOT Found!")      

    return accounts          