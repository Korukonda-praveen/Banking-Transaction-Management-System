# Banking Transaction Management System

A simple educational banking application developed using **Python** and **Streamlit**. This project demonstrates Object-Oriented Programming (OOP), basic banking operations, input validation, and TXT file handling.

## Features

- Customer registration with input validation
- Name validation (letters and spaces only)
- Phone number validation (exactly 10 digits)
- Email validation (must contain `@` and end with `.com`)
- Savings and Current account creation
- Deposit and withdrawal operations
- Fund transfer between active accounts
- Balance enquiry
- ₹1,000 minimum balance validation
- Unique Transaction ID generation
- Transaction history for active and closed accounts
- Account closure with simulated balance settlement
- TXT file storage and backup
- Separate amount input fields for different accounts and operations

## Requirements

- Python 3
- Streamlit

## Installation and How to Run

**1.** Keep `bank.py` and `banking_system.py` in the same project folder.

**2.** Open a terminal in the project folder.

**3.** Install Streamlit:

```bash
python -m pip install streamlit
```

**4.** Run the application:

```bash
python -m streamlit run banking_system.py
```

**5.** Open the application in your browser and select a feature from the sidebar.

## Project Workflow

1. **Start Application:** Run the Streamlit application.
2. **Customer Registration:** Enter the customer's name, 10-digit phone number, and valid `.com` email address. The system generates a Customer ID.
3. **Account Creation:** Select a Customer ID, choose Savings or Current Account, and enter an opening balance of at least ₹1,000.
4. **Banking Operations:** Perform deposits, withdrawals, fund transfers, and balance enquiries.
5. **Transaction History:** View transaction details and their unique Transaction IDs.
6. **Account Closure:** Close an account and record the remaining balance as a simulated settlement.
7. **Data Storage:** Customer, account, and transaction records are saved in a TXT file. A backup of the previous saved file is also maintained.

**Project Flow:**

Start → Customer Registration → Account Creation → Banking Operations → Transaction History → Account Closure

## Project Structure

```text
Banking-Transaction-Management-System/
│
├── bank.py
├── banking_system.py
├── data/
│   ├── bank_data.txt
│   └── bank_data.bak
│
└── README.md
```

- **bank.py:** Contains customer, account, banking operations, validation, transaction, and file storage logic.
- **banking_system.py:** Contains the Streamlit user interface.
- **data/bank_data.txt:** Stores customer, account, and transaction records. Created automatically.
- **data/bank_data.bak:** Stores a backup of the previous saved data snapshot.

## Banking Rules and Validations

- Minimum opening balance: ₹1,000.
- Minimum running balance: ₹1,000.
- Customer name must contain letters and spaces only.
- Phone number must contain exactly 10 digits.
- Email address must contain `@` and end with `.com`.
- Invalid amounts and customer details are rejected.
- Deposits and withdrawals must use positive amounts.
- Maximum two decimal places are allowed for transaction amounts.
- Fund transfers require two different active accounts.
- Closed accounts cannot be used for further transactions.
- Every transaction receives a unique Transaction ID.

## Python Concepts Used

- Variables and data types
- Functions and methods
- Classes and objects
- Object-Oriented Programming (OOP)
- Inheritance
- Dictionaries and lists
- Conditional statements
- Loops
- Exception handling
- File handling using TXT files
- Python modules: `os`, `shutil`, `datetime`, and `math`

## Testing

The application should be tested using both valid and invalid inputs.

Testing includes:

- Customer registration and input validation
- Account creation and minimum opening balance
- Deposit and withdrawal operations
- Minimum balance protection
- Fund transfer between accounts
- Invalid account and transaction details
- Transaction ID generation
- Transaction history
- Account closure
- Data saving and loading after restarting the application
- TXT file error handling

Add screenshots of your actual application and successful test cases to the repository.

## Important Note

This is an educational banking project developed for learning Python and Streamlit. It is not a real banking service. Account closure uses simulated balance settlement, and the TXT storage system is intended for demonstration purposes only.
