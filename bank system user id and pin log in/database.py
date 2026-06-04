class Account:
    def __init__(self, name, balance, accID, pin):
        self.name = name
        self.balance = balance
        self.accID = accID
        self.pin = pin

    def __str__(self):
        return f"name: {self.name}, balance: {self.balance}, accID: {self.accID}, pin: {self.pin}"

    @staticmethod 
    def deposite_money(name, pin, amount, accounts):
        for acc in accounts:
            if amount <=0:
                print("amount must be greater than 0")
                return
            if acc.name == name and acc.pin == pin:
                acc.balance += amount
                print("deposite successful")
                return
            
            print("ACCOUNT NOT FOUND. ")
            print("name or pin are inccorect")

    @staticmethod
    def withdraw_money(name, amount, enterID, accounts):
        if amount <=0:
                print("amount must be greater than 0")
                return
        for acc in accounts:
            if acc.name == name and acc.accID == enterID:
                if acc.balance >= amount:
                    acc.balance -= amount

                elif acc.balance < amount:
                    print("insufitient funds.")
                
                return
        print("ACCOUNT NOT FOUND. ")
        print("name or pin are inccorect")

    @staticmethod
    def transaction(senderID, senderPIN, amount, receiverID, accounts):

        if amount <= 0:
            print("Amount must be positive")
            return

        sender = None
        receiver = None

        for acc in accounts:
            if acc.accID == senderID and acc.pin == senderPIN:
                sender = acc
            if acc.accID == receiverID:
                receiver = acc
        if sender is None:
            print("Sender account not found")
            return
        
        if receiver is None:
            print("Receiver account not found")
            return
        
        if sender.balance < amount:
            print("Insufficient funds")
            return
        sender.balance -= amount
        receiver.balance += amount

        print("Transfer successful")
