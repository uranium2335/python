from database import Account

accounts = []

accounts.append(Account("bob", 100))
accounts.append(Account("bill", 200))
accounts.append(Account("tom", 300))
accounts.append(Account("max", 400))

print("_____Menu_____")
print("1. Create account")
print("2. Deposit")
print("3. Withdraw")
print("4. show all accounts")
print("5. transfer money")

answer = input("enter coresponding number: ")

if answer == "4":
    for acc in accounts:
        print(acc)

elif answer == "1":
    name = input("enter a name: ")
    balance = float(input("enter balance: "))
    accounts.append(Account(name, balance))

elif answer == "2":
    name = input("enter account name: ")
    amount = float(input("how much money: "))
    Account.deposite(name,amount,accounts)

elif answer == "3":
    name = input("enter name: ")
    amount = int(input("enter amount: "))

    account_check = Account.withdraw_money(name, accounts, amount)

elif answer == "5":
    sender = input("enter name: ")
    amount = int(input("enter amount: "))
    reciver = input("enter their name: ")

    Account.transfer_money(sender, amount, reciver, accounts)

for acc in accounts:
    print(acc)

