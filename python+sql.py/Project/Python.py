balance = 0
transactions = []

def deposit(amount):
    global balance
    balance += amount
    transactions.append(f'Deposited amount is: {amount}/-')
    print(amount, 'Deposited Amount Successfully')

def withdraw(amount):
    global balance
    if amount > balance:
        print('Insufficient Balance')
    else:
        balance -= amount
        transactions.append(f'Withdrawn amount is: {amount}/-')
        print(amount, 'Withdrawn Amount Successfully')

def checkBalance():
    print(f'Current Balance: {balance}')

def TransactionHistory():
    if not transactions:
        print('No transactions yet')
    else:
        print('---Transaction History---')
        for i in transactions:
            print('-', i)

def menu():
    while True:
        print('---Welcome to PyBank Banking---')
        print('1.Deposit')
        print('2.Withdraw')
        print('3.Check Balance')
        print('4.View Transaction History')
        print('5.Exit')

        choice = input('Enter your choice: ')

        if choice == '1':
            amount = int(input('Enter amount to deposit: '))
            deposit(amount)
        elif choice == '2':
            amount = int(input('Enter amount to withdraw: '))
            withdraw(amount)
        elif choice == '3':
            checkBalance()
        elif choice == '4':
            TransactionHistory()
        elif choice == '5':
            print('Thank you for using PyBank!')
            break
        else:
            print('Invalid choice, Please try again')

menu()
