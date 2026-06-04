import random
from database import Account

accounts = []
# --------------------- name, balance, id, pin
accounts.append(Account("bob", 100, 12345678, 1234))
accounts.append(Account("max", 200, 11223344, 9876))
print(accounts)
print("_____Menu_____")
print("1. Create account")
print("2. Deposit")
print("3. Withdraw")
print("4. show all accounts")
print("5. transfer money")

answer = int(input("enter coresponding menu number: "))

if answer == 1:
    name = input("enter name: ")
    balance = int(input("enter starting balance: "))
    accpin = int(input("enter your pin: "))
    num = random.randint(10_000_000, 99_999_999)

    accounts.append(Account(name, balance, num, accpin))

elif answer == 2:
    name = input("enter name: ")
    pin = int(input("enter your pin: "))
    amount = int(input("enter amount: "))

    Account.deposite_money(name, pin, amount, accounts)

elif answer == 3:
    name = input("enter name: ")
    enterID = int(input("enter account id: "))
    amount = int(input("enter amount: "))

    Account.withdraw_money(name, amount, enterID, accounts)

elif answer == 4:
    for acc in accounts:
        print(acc.name)

elif answer == 5:
    senderID = int(input("enter sender ID: "))
    senderPIN = int(input("enter sender pin: "))
    reciverID = int(input("enter reciver ID: "))
    amount = int(input("enter amount: "))

    Account.transaction(senderID, senderPIN, amount, reciverID, accounts)



for acc in accounts:
    print(acc)
