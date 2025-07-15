class BankAccount:
    def __init__(self, name, bank_account):
        self.name = name  # public atribute
        self.__bank_account = bank_account  # private attribute

    def deposit(self, amount):
        self.__bank_account += amount
        return f"deposit{amount} successfully"

    def withdraw(self, amount):
        if amount > self.__bank_account:
            return f"insufficient funds, you can withdraw only ${self.__bank_account}"
        else:
            self.__bank_account -= amount
            return f"withdraw {amount} successfully"

    def getbalance(self):
        return f"Remaining amount is ${self.__bank_account}"
# Example usage


acc = BankAccount("John Doe", 1000)
print(acc.deposit(90))
print(acc.getbalance())
print(acc.withdraw(10000))
print(acc.getbalance())
