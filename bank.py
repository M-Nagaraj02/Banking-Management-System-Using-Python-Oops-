from datetime import datetime
import random
import os
from dotenv import load_dotenv

load_dotenv()

ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")


class Bank:
    def __init__(self):
        self.accounts = {
            1001: {"name": "Swetha", "pin": 2455, "balance": 300000, "transactions": []},
            1002: {"name": "Nagaraj", "pin": 2703, "balance": 500000, "transactions": []},
            1003: {"name": "Sree", "pin": 5227, "balance": 400000, "transactions": []}
        }
        self.current_acc = None

    def generate_txn(self):
        return f"TXN{random.randint(100000, 999999)}"

    def add_transaction(self, acc_no, message):
        txn = self.generate_txn()
        time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.accounts[acc_no]["transactions"].append(f"{txn} | {message} | {time}")

    def login(self):
        print("\n===== SBI LOGIN =====")
        try:
            acc_no = int(input("Enter Account Number : "))
        except ValueError:
            print("Invalid Account Number")
            return False

        if acc_no not in self.accounts:
            print("Invalid Account Number")
            return False

        for _ in range(3):
            try:
                pin = int(input("Enter PIN : "))
            except ValueError:
                print("Invalid PIN")
                continue
            if pin == self.accounts[acc_no]["pin"]:
                self.current_acc = acc_no
                print(f"\nWelcome {self.accounts[acc_no]['name']}")
                return True
            print("Wrong PIN")

        print("Account Blocked")
        return False

    def deposit(self):
        try:
            amount = int(input("Enter Deposit Amount : ₹"))
        except ValueError:
            print("Invalid Amount")
            return
        if amount > 0:
            self.accounts[self.current_acc]["balance"] += amount
            self.add_transaction(self.current_acc, f"Deposit ₹{amount}")
            print("Deposit Successful")
        else:
            print("Invalid Amount")

    def withdraw(self):
        try:
            amount = int(input("Enter Withdrawal Amount : ₹"))
        except ValueError:
            print("Invalid Amount")
            return
        balance = self.accounts[self.current_acc]["balance"]
        if amount > balance:
            print("Transaction Failed")
            print("Insufficient Balance")
        elif amount <= 0:
            print("Invalid Amount")
        else:
            self.accounts[self.current_acc]["balance"] -= amount
            self.add_transaction(self.current_acc, f"Withdraw ₹{amount}")
            print("Withdrawal Successful")

    def fast_cash(self):
        print("\n===== FAST CASH =====")
        print("1. ₹500")
        print("2. ₹1000")
        print("3. ₹2000")
        print("4. ₹5000")
        try:
            choice = int(input("Select Option : "))
        except ValueError:
            print("Invalid Choice")
            return
        amounts = {1: 500, 2: 1000, 3: 2000, 4: 5000}
        if choice not in amounts:
            print("Invalid Choice")
            return
        amount = amounts[choice]
        if amount <= self.accounts[self.current_acc]["balance"]:
            self.accounts[self.current_acc]["balance"] -= amount
            self.add_transaction(self.current_acc, f"Fast Cash ₹{amount}")
            print(f"₹{amount} Withdrawn Successfully")
        else:
            print("Insufficient Balance")

    def cardless_deposit(self):
        print("\n===== CARDLESS DEPOSIT =====")
        try:
            acc_no = int(input("Enter Account Number : "))
        except ValueError:
            print("Invalid Account Number")
            return
        if acc_no not in self.accounts:
            print("Account Not Found")
            return
        name = input("Enter Account Holder Name : ")
        if name.lower() != self.accounts[acc_no]["name"].lower():
            print("Account Holder Name Mismatch")
            return
        try:
            amount = int(input("Enter Amount : ₹"))
        except ValueError:
            print("Invalid Amount")
            return
        if amount > 0:
            self.accounts[acc_no]["balance"] += amount
            self.add_transaction(acc_no, f"Cardless Deposit ₹{amount}")
            print("Deposit Successful")
        else:
            print("Invalid Amount")

    def transfer(self):
        print("\n===== FUND TRANSFER =====")
        try:
            receiver = int(input("Enter Receiver Account Number : "))
            amount = int(input("Enter Amount : ₹"))
        except ValueError:
            print("Invalid Input")
            return
        if receiver not in self.accounts:
            print("Receiver Account Not Found")
            return
        if amount > self.accounts[self.current_acc]["balance"]:
            print("Insufficient Balance")
            return
        if amount <= 0:
            print("Invalid Amount")
            return
        self.accounts[self.current_acc]["balance"] -= amount
        self.accounts[receiver]["balance"] += amount
        self.add_transaction(self.current_acc, f"Transfer To A/C {receiver} ₹{amount}")
        self.add_transaction(receiver, f"Received From A/C {self.current_acc} ₹{amount}")
        print("Transfer Successful")

    def balance_enquiry(self):
        acc = self.accounts[self.current_acc]
        print("\n===== ACCOUNT DETAILS =====")
        print("Name :", acc["name"])
        print("Account No :", self.current_acc)
        print("Balance : ₹", acc["balance"])

    def mini_statement(self):
        print("\n===== MINI STATEMENT =====")
        trans = self.accounts[self.current_acc]["transactions"]
        if not trans:
            print("No Transactions")
        else:
            for transaction in trans:
                print(transaction)

    def change_pin(self):
        try:
            old_pin = int(input("Enter Old PIN : "))
            new_pin = int(input("Enter New PIN : "))
        except ValueError:
            print("Invalid PIN")
            return
        if old_pin != self.accounts[self.current_acc]["pin"]:
            print("Incorrect Old PIN")
            return
        self.accounts[self.current_acc]["pin"] = new_pin
        print("PIN Changed Successfully")

    def admin_panel(self):
        print("\n===== ADMIN LOGIN =====")
        username = input("Username : ")
        password = input("Password : ")

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            while True:
                print("\n===== ADMIN PANEL =====")
                print("1. View All Accounts")
                print("2. Total Customers")
                print("3. Total Bank Balance")
                print("4. Exit")
                try:
                    choice = int(input("Enter Choice : "))
                except ValueError:
                    print("Invalid Choice")
                    continue

                if choice == 1:
                    for acc, details in self.accounts.items():
                        print(f"\nA/C : {acc}")
                        print(f"Name : {details['name']}")
                        print(f"Balance : ₹{details['balance']}")
                elif choice == 2:
                    print("Total Customers :", len(self.accounts))
                elif choice == 3:
                    total = sum(account["balance"] for account in self.accounts.values())
                    print("Total Bank Balance : ₹", total)
                elif choice == 4:
                    break
                else:
                    print("Invalid Choice")
        else:
            print("Invalid Admin Credentials")

    def menu(self):
        while True:
            print("\n===== SBI MENU =====")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Fast Cash")
            print("4. Cardless Deposit")
            print("5. Fund Transfer")
            print("6. Balance Enquiry")
            print("7. Mini Statement")
            print("8. Change PIN")
            print("9. Admin Panel")
            print("10. Exit")

            try:
                choice = int(input("Enter Choice : "))
            except ValueError:
                print("Invalid Choice")
                continue

            actions = {
                1: self.deposit,
                2: self.withdraw,
                3: self.fast_cash,
                4: self.cardless_deposit,
                5: self.transfer,
                6: self.balance_enquiry,
                7: self.mini_statement,
                8: self.change_pin,
                9: self.admin_panel
            }

            if choice in actions:
                actions[choice]()
            elif choice == 10:
                print("Thank You For Banking With SBI")
                break
            else:
                print("Invalid Choice")
