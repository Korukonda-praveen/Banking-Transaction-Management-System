
# =========================================================
# Project Name : Banking Transaction Management System
# File Name    : bank.py
# Description  : Backend logic of the banking system
# =========================================================

import os
import shutil
import math
from datetime import datetime


# =========================================================
# 1. BANK RULES
# =========================================================

MINIMUM_BALANCE = 1000.00
MAXIMUM_AMOUNT = 999999999999.99


# =========================================================
# 2. CUSTOMER CLASS
# =========================================================

class Customer:

    def __init__(self, customer_id, name, phone, email):

        self.customer_id = customer_id
        self.name = name
        self.phone = phone
        self.email = email

    def get_phone(self):
        return self.phone

    def get_email(self):
        return self.email

    def get_details(self):

        return {
            "Customer ID": self.customer_id,
            "Name": self.name,
            "Phone": self.phone,
            "Email": self.email
        }


# =========================================================
# 3. ACCOUNT CLASS
# =========================================================

class Account:

    def __init__(self, account_number, customer_id,
                 account_type, balance):

        self.account_number = account_number
        self.customer_id = customer_id
        self.account_type = account_type
        self.balance = balance
        self.status = "Active"
        self.transaction_history = []

    def get_balance(self):

        return self.balance

    def get_details(self):

        return {
            "Account Number": self.account_number,
            "Customer ID": self.customer_id,
            "Account Type": self.account_type,
            "Balance": self.balance,
            "Status": self.status
        }

    def deposit(self, amount):

        self.balance += amount

        return self.balance

    def withdraw(self, amount):

        if self.balance - amount < MINIMUM_BALANCE:

            raise ValueError(
                "Minimum balance of Rs. 1000 must be maintained."
            )

        self.balance -= amount

        return self.balance


# =========================================================
# 4. SAVINGS ACCOUNT CLASS
# =========================================================

class SavingsAccount(Account):

    def __init__(self, account_number, customer_id, balance):

        super().__init__(
            account_number,
            customer_id,
            "Savings Account",
            balance
        )


# =========================================================
# 5. CURRENT ACCOUNT CLASS
# =========================================================

class CurrentAccount(Account):

    def __init__(self, account_number, customer_id, balance):

        super().__init__(
            account_number,
            customer_id,
            "Current Account",
            balance
        )


# =========================================================
# 6. BANK CLASS
# =========================================================

class Bank:

    def __init__(self):

        self.customers = {}
        self.accounts = {}
        self.closed_accounts = {}

        self.customer_counter = 1
        self.account_counter = 1001
        self.transaction_counter = 1

        self.data_folder = "data"
        self.file_name = "data/bank_data.txt"
        self.backup_file = "data/bank_data.bak"

        if not os.path.exists(self.data_folder):
            os.makedirs(self.data_folder)

        self.refresh()


    # =====================================================
    # 7. VALIDATE CUSTOMER DETAILS
    # =====================================================

    
    def validate_customer(self, name, phone, email):    

        name = name.strip()
        phone = phone.strip()
        email = email.strip()

        # Name validation: letters and spaces only
        if not name or not name.replace(" ", "").isalpha():
            raise ValueError("Name must contain letters only.")

        # Phone validation: exactly 10 digits
        if not phone.isdigit() or len(phone) != 10:
            raise ValueError("Phone number must contain exactly 10 digits.")

        # Email validation: must contain @ and end with .com
        if "@" not in email or not email.lower().endswith(".com"):
            raise ValueError("Enter a valid email ending with .com.")

        if email.count("@") != 1 or " " in email:
            raise ValueError("Enter a valid email address.")

        if email.startswith("@") or email.endswith("@"):
            raise ValueError("Enter a valid email address.")

        if ".." in email:
            raise ValueError("Enter a valid email address.")

        return name, phone, email


    # =====================================================
    # 8. VALIDATE MONEY AMOUNT
    # =====================================================

    def validate_amount(self, amount):

        if isinstance(amount, bool):
            raise ValueError("Enter a valid amount.")

        if not isinstance(amount, (int, float)):
            raise ValueError("Enter a valid amount.")

        if not math.isfinite(amount):
            raise ValueError("Enter a valid amount.")

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        if amount > MAXIMUM_AMOUNT:
            raise ValueError("Amount is too large.")

        if round(amount, 2) != amount:
            raise ValueError(
                "Maximum two decimal places are allowed."
            )

        return float(amount)


    # =====================================================
    # 9. GENERATE TRANSACTION ID
    # =====================================================

    def generate_transaction_id(self):

        transaction_id = "TXN" + str(self.transaction_counter)

        self.transaction_counter += 1

        return transaction_id


    # =====================================================
    # 10. RECORD TRANSACTION
    # =====================================================

    def record_transaction(self, account, transaction_type,
                           amount, details, reference):

        date = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        transaction = (
            date + " | " +
            transaction_type + " | Rs. " +
            str(round(amount, 2)) + " | " +
            details + " | " +
            reference
        )

        account.transaction_history.append(transaction)


    # =====================================================
    # 11. REGISTER CUSTOMER
    # =====================================================

    def register_customer(self, name, phone, email):

        name, phone, email = self.validate_customer(
            name, phone, email
        )

        customer_id = "C" + str(self.customer_counter).zfill(3)

        self.customer_counter += 1

        customer = Customer(
            customer_id,
            name,
            phone,
            email
        )

        self.customers[customer_id] = customer

        self.save_data()

        return customer


    # =====================================================
    # 12. CREATE ACCOUNT
    # =====================================================

    def create_account(self, customer_id, account_type,
                       initial_deposit):

        if customer_id not in self.customers:
            raise ValueError("Customer does not exist.")

        if account_type not in [
            "Savings Account",
            "Current Account"
        ]:
            raise ValueError("Invalid account type.")

        initial_deposit = self.validate_amount(initial_deposit)

        if initial_deposit < MINIMUM_BALANCE:
            raise ValueError(
                "Minimum opening balance must be Rs. 1000."
            )

        account_number = str(self.account_counter)

        self.account_counter += 1

        if account_type == "Savings Account":

            account = SavingsAccount(
                account_number,
                customer_id,
                initial_deposit
            )

        else:

            account = CurrentAccount(
                account_number,
                customer_id,
                initial_deposit
            )

        self.accounts[account_number] = account

        reference = self.generate_transaction_id()

        self.record_transaction(
            account,
            "Opening Deposit",
            initial_deposit,
            "Initial account deposit",
            reference
        )

        self.save_data()

        return account


    # =====================================================
    # 13. DEPOSIT MONEY
    # =====================================================

    def deposit(self, account_number, amount):

        if account_number not in self.accounts:
            raise ValueError("Account does not exist.")

        account = self.accounts[account_number]

        if account.status != "Active":
            raise ValueError("Account is closed.")

        amount = self.validate_amount(amount)

        if account.balance + amount > MAXIMUM_AMOUNT:
            raise ValueError("Maximum account balance exceeded.")

        balance = account.deposit(amount)

        reference = self.generate_transaction_id()

        self.record_transaction(
            account,
            "Deposit",
            amount,
            "Money deposited",
            reference
        )

        self.save_data()

        return balance


    # =====================================================
    # 14. WITHDRAW MONEY
    # =====================================================

    def withdraw(self, account_number, amount):

        if account_number not in self.accounts:
            raise ValueError("Account does not exist.")

        account = self.accounts[account_number]

        if account.status != "Active":
            raise ValueError("Account is closed.")

        amount = self.validate_amount(amount)

        balance = account.withdraw(amount)

        reference = self.generate_transaction_id()

        self.record_transaction(
            account,
            "Withdrawal",
            amount,
            "Money withdrawn",
            reference
        )

        self.save_data()

        return balance


    # =====================================================
    # 15. TRANSFER FUNDS
    # =====================================================

    def transfer_funds(self, sender_account_no,
                       receiver_account_no, amount):

        if sender_account_no not in self.accounts:
            raise ValueError("Sender account does not exist.")

        if receiver_account_no not in self.accounts:
            raise ValueError("Receiver account does not exist.")

        if sender_account_no == receiver_account_no:
            raise ValueError("Cannot transfer to the same account.")

        sender = self.accounts[sender_account_no]
        receiver = self.accounts[receiver_account_no]

        if sender.status != "Active" or receiver.status != "Active":
            raise ValueError("Both accounts must be active.")

        amount = self.validate_amount(amount)

        if sender.balance - amount < MINIMUM_BALANCE:
            raise ValueError(
                "Insufficient balance. Minimum balance of Rs. 1000 must be maintained."
            )

        if receiver.balance + amount > MAXIMUM_AMOUNT:
            raise ValueError("Receiver balance limit exceeded.")

        sender.balance -= amount
        receiver.balance += amount

        reference = self.generate_transaction_id()

        self.record_transaction(
            sender,
            "Transfer Out",
            amount,
            "Transferred to " + receiver_account_no,
            reference
        )

        self.record_transaction(
            receiver,
            "Transfer In",
            amount,
            "Received from " + sender_account_no,
            reference
        )

        self.save_data()

        return reference


    # =====================================================
    # 16. GET CUSTOMER DETAILS
    # =====================================================

    def get_customer_details(self, customer_id):

        if customer_id not in self.customers:
            raise ValueError("Customer does not exist.")

        return self.customers[customer_id].get_details()


    # =====================================================
    # 17. GET ACCOUNT DETAILS
    # =====================================================

    def get_account_details(self, account_number):

        if account_number not in self.accounts:
            raise ValueError("Account does not exist.")

        return self.accounts[account_number].get_details()


    # =====================================================
    # 18. GET TRANSACTION HISTORY
    # =====================================================

    def get_transaction_history(self, account_number):

        if account_number not in self.accounts:
            raise ValueError("Account does not exist.")

        account = self.accounts[account_number]

        return account.transaction_history, account.status


    # =====================================================
    # 19. CLOSE ACCOUNT
    # =====================================================

    def close_account(self, account_number):

        if account_number not in self.accounts:
            raise ValueError("Account does not exist.")

        account = self.accounts[account_number]

        if account.status == "Closed":
            raise ValueError("Account is already closed.")

        settlement_amount = account.balance

        account.balance = 0.00
        account.status = "Closed"

        reference = self.generate_transaction_id()

        self.record_transaction(
            account,
            "Account Closure",
            settlement_amount,
            "Account closed",
            reference
        )

        self.closed_accounts[account_number] = account

        self.save_data()

        return settlement_amount


    # =====================================================
    # 20. GET CUSTOMER IDS
    # =====================================================

    def get_customer_ids(self):

        return list(self.customers.keys())


    # =====================================================
    # 21. GET ACTIVE ACCOUNT IDS
    # =====================================================

    def get_active_account_ids(self):

        active_ids = []

        for account_number, account in self.accounts.items():

            if account.status == "Active":
                active_ids.append(account_number)

        return active_ids


    # =====================================================
    # 22. GET ALL ACCOUNT IDS
    # =====================================================

    def get_all_account_ids(self):

        return list(self.accounts.keys())


    # =====================================================
    # 23. SAVE DATA INTO TXT FILE
    # =====================================================

    def save_data(self):

        if os.path.exists(self.file_name):

            shutil.copy(
                self.file_name,
                self.backup_file
            )

        with open(self.file_name, "w") as file:

            for customer in self.customers.values():

                file.write(
                    "C|" +
                    customer.customer_id + "|" +
                    customer.name + "|" +
                    customer.phone + "|" +
                    customer.email + "\n"
                )

            for account in self.accounts.values():

                file.write(
                    "A|" +
                    account.account_number + "|" +
                    account.customer_id + "|" +
                    account.account_type + "|" +
                    str(account.balance) + "|" +
                    account.status + "\n"
                )

                for transaction in account.transaction_history:

                    file.write(
                        "T|" +
                        account.account_number + "|" +
                        transaction + "\n"
                    )


    # =====================================================
    # 24. LOAD DATA FROM TXT FILE
    # =====================================================

    def refresh(self):

        self.customers = {}
        self.accounts = {}
        self.closed_accounts = {}

        self.customer_counter = 1
        self.account_counter = 1001
        self.transaction_counter = 1

        if not os.path.exists(self.file_name):
            return

        try:

            with open(self.file_name, "r") as file:

                lines = file.readlines()

            for line in lines:

                line = line.strip()

                if not line:
                    continue

                # Keep transaction details together
                if line.startswith("T|"):
                    parts = line.split("|", 2)
                else:
                    parts = line.split("|")

                # Load customer records
                if parts[0] == "C":

                    if len(parts) != 5:
                        raise ValueError("Invalid customer record.")

                    customer_id = parts[1]

                    name, phone, email = self.validate_customer(
                        parts[2],
                        parts[3],
                        parts[4]
                    )

                    if customer_id in self.customers:
                        raise ValueError("Duplicate customer ID.")

                    if not customer_id.startswith("C"):
                        raise ValueError("Invalid customer ID.")

                    customer = Customer(
                        customer_id,
                        name,
                        phone,
                        email
                    )

                    self.customers[customer_id] = customer

                    number = int(customer_id[1:])

                    if number >= self.customer_counter:
                        self.customer_counter = number + 1

                # Load account records
                elif parts[0] == "A":

                    if len(parts) != 6:
                        raise ValueError("Invalid account record.")

                    account_number = parts[1]
                    customer_id = parts[2]
                    account_type = parts[3]
                    balance = float(parts[4])
                    status = parts[5]

                    if not account_number.isdigit():
                        raise ValueError("Invalid account number.")

                    if account_number in self.accounts:
                        raise ValueError("Duplicate account number.")

                    if customer_id not in self.customers:
                        raise ValueError("Account customer not found.")

                    if account_type == "Savings Account":

                        account = SavingsAccount(
                            account_number,
                            customer_id,
                            balance
                        )

                    elif account_type == "Current Account":

                        account = CurrentAccount(
                            account_number,
                            customer_id,
                            balance
                        )

                    else:
                        raise ValueError("Invalid account type.")

                    if not math.isfinite(balance):
                        raise ValueError("Invalid account balance.")

                    if balance < 0 or balance > MAXIMUM_AMOUNT:
                        raise ValueError("Invalid account balance.")

                    if round(balance, 2) != balance:
                        raise ValueError("Invalid account balance.")

                    if status not in ["Active", "Closed"]:
                        raise ValueError("Invalid account status.")

                    if status == "Closed" and balance != 0:
                        raise ValueError("Invalid closed account balance.")

                    if status == "Active" and balance < MINIMUM_BALANCE:
                        raise ValueError("Invalid active account balance.")

                    account.status = status

                    self.accounts[account_number] = account

                    if status == "Closed":
                        self.closed_accounts[account_number] = account

                    number = int(account_number)

                    if number >= self.account_counter:
                        self.account_counter = number + 1

                # Load transaction records
                elif parts[0] == "T":

                    if len(parts) != 3:
                        raise ValueError("Invalid transaction record.")

                    account_number = parts[1]

                    if account_number not in self.accounts:
                        raise ValueError("Transaction account not found.")

                    transaction = parts[2]

                    self.accounts[account_number].transaction_history.append(
                        transaction
                    )

                    reference = transaction.split(" | ")[-1]

                    if reference.startswith("TXN"):

                        number = int(reference[3:])

                        if number >= self.transaction_counter:
                            self.transaction_counter = number + 1

                else:

                    raise ValueError("Unknown record type.")

        except Exception as error:

            self.customers = {}
            self.accounts = {}
            self.closed_accounts = {}

            raise ValueError(
                "Unable to load banking data. Please check the TXT file. "
                + str(error)
            )
