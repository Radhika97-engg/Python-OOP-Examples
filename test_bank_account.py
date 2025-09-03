from Bank_Account import Bank_Account

# Sample test scenario
my_account = Bank_Account('Jose', 100)
print(my_account)

#Test_Case_1:
my_account.deposit(50)
my_account.withdraw(500)

#Test_Case_2:
my_account.deposit(400)
my_account.withdraw(500)
