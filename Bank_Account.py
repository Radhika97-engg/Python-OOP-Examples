class Bank_Account():
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, deposit_amount):
        self.balance += deposit_amount
        print(f'We just added ${deposit_amount} to your account')

    def withdraw(self, withdraw_amount):
        if withdraw_amount <= self.balance:
            self.balance -= withdraw_amount
            print(f'{withdraw_amount} is withdrawn from your account, current balance is {self.balance}')
        else:
            print('Funds Unavailable')

    def __str__(self):
        return f"Owner: {self.owner}\nBalance: {self.balance}"
