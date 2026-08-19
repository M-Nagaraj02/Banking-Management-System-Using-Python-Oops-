from bank import Bank

bank = Bank()

if bank.login():
    bank.menu()
