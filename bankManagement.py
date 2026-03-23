class BankAccount:

    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance
        self.withdraw_count = 0

    def fraud_check(self, amount):

        # Rule 1: Large withdrawal gives fraud alert
        if amount > 50000:
            print("⚠ FRAUD ALERT: Large transaction detected!")

        # Rule 2: Too many withdrawals again show fraud alert
        if self.withdraw_count >= 3:
            print("⚠ FRAUD ALERT: Too many withdrawals!")

        # Rule 3: Withdrawal > 80% of balance fraud alert
        if amount > (0.8 * self.balance):
            print("⚠ FRAUD ALERT: Unusual large withdrawal compared to balance!")

    def deposit(self, amount):
        self.balance += amount
        print("Amount Deposited:", amount)

    def withdraw(self, amount):

        if amount > self.balance:
            print("⚠ FRAUD ALERT: Attempted withdrawal beyond balance!")
            return

        self.fraud_check(amount)

        self.balance -= amount
        self.withdraw_count += 1

        print("Amount Withdrawn:", amount)

    def display(self):
        print("Account Number:", self.acc_no)
        print("Account Holder:", self.name)
        print("Balance:", self.balance)


accounts = {}

while True:

    print("\n----- Bank Management System -----")
    print("1 Create Account")
    print("2 Deposit Money")
    print("3 Withdraw Money")
    print("4 Check Balance")
    print("5 Display Account")
    print("6 Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        acc = input("Enter Account Number: ")
        name = input("Enter Name: ")
        bal = float(input("Enter Initial Balance: "))

        accounts[acc] = BankAccount(acc, name, bal)
        print("Account Created Successfully")

    elif choice == 2:
        acc = input("Enter Account Number: ")
        amt = float(input("Enter Amount: "))
        accounts[acc].deposit(amt)

    elif choice == 3:
        acc = input("Enter Account Number: ")
        amt = float(input("Enter Amount: "))
        accounts[acc].withdraw(amt)

    elif choice == 4:
        acc = input("Enter Account Number: ")
        print("Balance:", accounts[acc].balance)

    elif choice == 5:
        acc = input("Enter Account Number: ")
        accounts[acc].display()

    elif choice == 6:
        print("System Closed")
        break

    else:
        print("Invalid Choice")