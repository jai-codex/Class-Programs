def show_statistics(accounts):

    if len(accounts) == 0:
        print("No Accounts Found!")
        return

    balances = [] 

    for account in accounts:
        balances.append(account.get_balance()) 

    print("------ ATM STATISTICS ------")
    print("Total Accounts:", len(accounts))
    print("Total Balance:", sum(balances))
    print("Higest Balance:", max(balances))
    print("Lowest Balance:", min(balances))
    print("Average Balance:", sum(balances)/ len(balances))
    print("----------------------------")

    