class Account:
    # constructor
    # self is like this in java
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    # print format
    def __str__(self):
        return f"name: {self.name}, balance: {self.balance}"

    # removes the need of self.
    @staticmethod
    def deposite(name, amount, accounts):
        for acc in accounts:
            if acc.name == name:
                acc.balance += amount

    @staticmethod
    def withdraw_money(name, accounts, amount):
        for acc in accounts:
            if acc.name == name:
                if acc.balance - amount < 0:
                    return False # your poor

                acc.balance -= amount
                return True

        return False # no account found

    @staticmethod
    def transfer_money(sender, amount, reciver, accounts):
        for acc in accounts:
            if acc.name == sender:
                if acc.balance - amount < 0:
                    return False ## your poor

                acc.balance -= amount  # takes money from sender

                for acc in accounts:
                    if acc.name == reciver:
                        acc.balance += amount


