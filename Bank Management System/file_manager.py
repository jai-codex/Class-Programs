from account import BankAccount


def save_accounts(accounts):

    file = open("Account.txt", "w")

    for account in accounts:

        file.write(
            f"{account.name}:{account.get_account_no()}:{account.get_balance()}\n"
        )

    file.close()

    print("Accounts saved successfully!")


def load_accounts():

    accounts = []

    try:

        file = open("Account.txt", "r")

        for line in file:

            name, account_no, balance = line.strip().split(":")

            account = BankAccount(name, int(account_no), int(balance))

            accounts.append(account)

        file.close()

        print("Accounts loaded successfully!")

    except FileNotFoundError:
        print("Account.txt not found!")

    return accounts
