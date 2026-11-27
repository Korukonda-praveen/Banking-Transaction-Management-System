
# =============================================================
# Project : Banking Transaction Management System
# File    : banking_system.py
# Purpose : Streamlit frontend
# =============================================================

import streamlit as st
from bank import Bank


# =============================================================
# 1. PAGE CONFIGURATION
# =============================================================

st.set_page_config(
    page_title="Smart Banking System",
    page_icon="🏦",
    layout="wide"
)


# =============================================================
# 2. SESSION STATE
# =============================================================

if "module_menu" not in st.session_state:
    st.session_state.module_menu = "Home"

if "registered_customer_id" not in st.session_state:
    st.session_state.registered_customer_id = None

if "last_account_number" not in st.session_state:
    st.session_state.last_account_number = None


# =============================================================
# 3. NAVIGATION FUNCTION
# =============================================================

def go_to_module(module_name):

    st.session_state.module_menu = module_name


# =============================================================
# 4. INITIALIZE BANK
# =============================================================

try:

    if "bank" not in st.session_state:
        st.session_state.bank = Bank()

    bank = st.session_state.bank

    # Load the latest saved banking records.
    bank.refresh()

except (ValueError, OSError, UnicodeError, RuntimeError) as error:

    st.error(f"Unable to load banking data: {error}")
    st.stop()


# =============================================================
# 5. SIDEBAR NAVIGATION
# =============================================================

st.sidebar.title("🏦 Smart Banking")

st.sidebar.caption(
    "Banking Management System"
)

menu = [
    "Home",
    "Customer Registration",
    "Account Creation",
    "Deposit",
    "Withdrawal",
    "Fund Transfer",
    "Balance Enquiry",
    "Minimum Balance Validation",
    "Transaction History",
    "Account Closure"
]

choice = st.sidebar.selectbox(
    "Select Module",
    menu,
    key="module_menu"
)

st.sidebar.divider()

st.sidebar.info(
    "Minimum opening balance: ₹1,000.00\n\n"
    "Minimum running balance: ₹1,000.00"
)

st.sidebar.caption(
    "Developed using Python and Streamlit"
)


# =============================================================
# 6. HOME DASHBOARD
# =============================================================

if choice == "Home":

    st.title("🏦 Smart Banking System")

    st.caption(
        "Welcome to your banking management dashboard. "
        "Manage customers, accounts and transactions easily."
    )

    st.divider()

    # ---------------------------------------------------------
    # BANKING SERVICES
    # ---------------------------------------------------------

    st.subheader("💳 Banking Services")

    st.caption(
        "Choose a service to manage your banking operations."
    )

    col1, col2 = st.columns(2)

    # LEFT COLUMN
    with col1:

        with st.container(border=True):

            st.subheader("👤 Customer Registration")

            st.caption(
                "Register customers using their personal details."
            )

            st.button(
                "Register Customer",
                key="home_register",
                use_container_width=True,
                on_click=go_to_module,
                args=("Customer Registration",)
            )

        with st.container(border=True):

            st.subheader("🏦 Account Creation")

            st.caption(
                "Create Savings and Current bank accounts."
            )

            st.button(
                "Create Account",
                key="home_create",
                use_container_width=True,
                on_click=go_to_module,
                args=("Account Creation",)
            )

        with st.container(border=True):

            st.subheader("💰 Deposit Money")

            st.caption(
                "Deposit money into an active bank account."
            )

            st.button(
                "Make Deposit",
                key="home_deposit",
                use_container_width=True,
                on_click=go_to_module,
                args=("Deposit",)
            )

        with st.container(border=True):

            st.subheader("💸 Withdrawal")

            st.caption(
                "Withdraw money while maintaining "
                "the minimum balance."
            )

            st.button(
                "Withdraw Money",
                key="home_withdraw",
                use_container_width=True,
                on_click=go_to_module,
                args=("Withdrawal",)
            )

    # RIGHT COLUMN
    with col2:

        with st.container(border=True):

            st.subheader("🔄 Fund Transfer")

            st.caption(
                "Transfer funds between active accounts."
            )

            st.button(
                "Transfer Funds",
                key="home_transfer",
                use_container_width=True,
                on_click=go_to_module,
                args=("Fund Transfer",)
            )

        with st.container(border=True):

            st.subheader("💳 Balance Enquiry")

            st.caption(
                "Check the available balance of an account."
            )

            st.button(
                "Check Balance",
                key="home_balance",
                use_container_width=True,
                on_click=go_to_module,
                args=("Balance Enquiry",)
            )

        with st.container(border=True):

            st.subheader("📜 Transaction History")

            st.caption(
                "View account transaction records."
            )

            st.button(
                "View Transactions",
                key="home_history",
                use_container_width=True,
                on_click=go_to_module,
                args=("Transaction History",)
            )

        with st.container(border=True):

            st.subheader("🔒 Account Closure")

            st.caption(
                "Close an account with simulated settlement."
            )

            st.button(
                "Close Account",
                key="home_close",
                use_container_width=True,
                on_click=go_to_module,
                args=("Account Closure",)
            )

    st.divider()

    # ---------------------------------------------------------
    # BANKING RULES
    # ---------------------------------------------------------

    st.subheader("📌 Important Banking Rules")

    st.info(
        "Minimum opening balance: ₹1,000.00"
    )

    st.info(
        "Minimum running balance: ₹1,000.00"
    )

    st.caption(
        "Educational banking application developed using "
        "Python, OOP, Streamlit and TXT storage."
    )

    st.divider()

    st.caption(
        "Banking Transaction Management System | Python Project"
    )


# =============================================================
# 7. CUSTOMER REGISTRATION
# =============================================================

elif choice == "Customer Registration":

    st.title("👤 Customer Registration")

    st.caption(
        "Register a new customer in the banking system."
    )

    with st.form("customer_registration_form"):

        name = st.text_input(
            "Full Name",
            placeholder="Enter customer name"
        )

        phone = st.text_input(
            "Phone Number",
            placeholder="Enter phone number"
        )

        email = st.text_input(
            "Email Address",
            placeholder="Enter email address"
        )

        submitted = st.form_submit_button(
            "Register Customer",
            type="primary"
        )

    if submitted:

        try:

            customer = bank.register_customer(
                name,
                phone,
                email
            )

        except (ValueError, OSError, UnicodeError, RuntimeError) as error:

            st.error(f"Registration failed: {error}")

        else:

            st.session_state.registered_customer_id = (
                customer.customer_id
            )

            st.success(
                "Customer registered successfully!"
            )

            st.subheader("Customer Details")

            col1, col2 = st.columns(2)

            with col1:

                st.write(
                    "**Customer ID:**",
                    customer.customer_id
                )

                st.write(
                    "**Customer Name:**",
                    customer.name
                )

            with col2:

                st.write(
                    "**Phone Number:**",
                    customer.get_phone()
                )

                st.write(
                    "**Email Address:**",
                    customer.get_email()
                )

    registered_id = st.session_state.registered_customer_id

    if (
        registered_id is not None
        and registered_id in bank.get_customer_ids()
    ):

        st.divider()

        st.button(
            "➡️ Proceed to Account Creation",
            on_click=go_to_module,
            args=("Account Creation",),
            type="primary",
            key="proceed_account_creation"
        )


# =============================================================
# 8. ACCOUNT CREATION
# =============================================================

elif choice == "Account Creation":

    st.title("🏦 Account Creation")

    st.caption(
        "Create a Savings or Current account for a customer."
    )

    customer_ids = bank.get_customer_ids()

    if not customer_ids:

        st.warning(
            "No customers found. Please register a customer first."
        )

        st.button(
            "Register Customer",
            on_click=go_to_module,
            args=("Customer Registration",),
            key="create_register_navigation"
        )

    else:

        default_index = 0

        registered_id = st.session_state.registered_customer_id

        if registered_id in customer_ids:

            default_index = customer_ids.index(registered_id)

        customer_id = st.selectbox(
            "Select Customer ID",
            customer_ids,
            index=default_index,
            key="create_customer"
        )

        try:

            customer_details = bank.get_customer_details(
                customer_id
            )

            st.write("### Selected Customer")

            st.write(customer_details)

        except (ValueError, OSError, UnicodeError, RuntimeError) as error:

            st.error(f"Unable to load customer details: {error}")

        account_type = st.selectbox(
            "Select Account Type",
            [
                "Savings Account",
                "Current Account"
            ],
            key="create_account_type"
        )

        opening_amount = st.number_input(
            "Initial Deposit (₹)",
            min_value=1000.0,
            value=1000.0,
            step=500.0,
            key="opening_amount"
        )

        if st.button(
            "Create Account",
            type="primary",
            key="create_account_button"
        ):

            try:

                account = bank.create_account(
                    customer_id,
                    account_type,
                    opening_amount
                )

            except (ValueError, OSError, UnicodeError, RuntimeError) as error:

                st.error(f"Account creation failed: {error}")

            else:

                st.session_state.last_account_number = (
                    account.account_number
                )

                st.success(
                    "Account created successfully!"
                )

                st.subheader("New Account Details")

                st.write(
                    "**Account Number:**",
                    account.account_number
                )

                st.write(
                    "**Customer ID:**",
                    account.customer_id
                )

                st.write(
                    "**Account Type:**",
                    account.account_type
                )

                st.metric(
                    "Opening Balance",
                    f"₹{account.get_balance():,.2f}"
                )


# =============================================================
# 9. DEPOSIT
# =============================================================

elif choice == "Deposit":

    st.title("💰 Deposit Money")

    st.caption(
        "Deposit money into an active bank account."
    )

    account_ids = bank.get_active_account_ids()

    if not account_ids:

        st.warning("No active accounts available.")

    else:

        account_number = st.selectbox(
            "Select Account Number",
            account_ids,
            key="deposit_account"
        )

        amount = st.number_input(
            "Deposit Amount (₹)",
            min_value=0.0,
            value=100.0,
            step=100.0,
             key=f"deposit_amount_{account_number}"
        )

        if st.button(
            "Deposit Money",
            type="primary",
            key="deposit_button"
        ):

            try:

                new_balance = bank.deposit(
                    account_number,
                    amount
                )

            except (ValueError, OSError, UnicodeError, RuntimeError) as error:

                st.error(f"Deposit failed: {error}")

            else:

                st.success(
                    "Deposit completed successfully!"
                )

                st.metric(
                    "Updated Balance",
                    f"₹{new_balance:,.2f}"
                )


# =============================================================
# 10. WITHDRAWAL
# =============================================================

elif choice == "Withdrawal":

    st.title("💸 Withdraw Money")

    st.caption(
        "Withdraw money from an active bank account."
    )

    account_ids = bank.get_active_account_ids()

    if not account_ids:

        st.warning("No active accounts available.")

    else:

        account_number = st.selectbox(
            "Select Account Number",
            account_ids,
            key="withdraw_account"
        )

        amount = st.number_input(
            "Withdrawal Amount (₹)",
            min_value=0.0,
            value=100.0,
            step=100.0,
           key=f"withdraw_amount_{account_number}"
        )

        if st.button(
            "Withdraw Money",
            type="primary",
            key="withdraw_button"
        ):

            try:

                new_balance = bank.withdraw(
                    account_number,
                    amount
                )

            except (ValueError, OSError, UnicodeError, RuntimeError) as error:

                st.error(f"Withdrawal failed: {error}")

            else:

                st.success(
                    "Withdrawal completed successfully!"
                )

                st.metric(
                    "Updated Balance",
                    f"₹{new_balance:,.2f}"
                )


# =============================================================
# 11. FUND TRANSFER
# =============================================================

elif choice == "Fund Transfer":

    st.title("🔄 Fund Transfer")

    st.caption(
        "Transfer money between two active bank accounts."
    )

    account_ids = bank.get_active_account_ids()

    if len(account_ids) < 2:

        st.warning(
            "At least two active accounts are required."
        )

    else:

        sender = st.selectbox(
            "Sender Account",
            account_ids,
            key="sender_account"
        )

        receiver_options = [
            account
            for account in account_ids
            if account != sender
        ]

        receiver = st.selectbox(
            "Receiver Account",
            receiver_options,
            key=f"receiver_account_{sender}"
        )

        amount = st.number_input(
            "Transfer Amount (₹)",
            min_value=0.0,
            value=100.0,
            step=100.0,
            key=f"transfer_amount_{sender}_{receiver}"
        )

        if st.button(
            "Transfer Money",
            type="primary",
            key="transfer_button"
        ):

            try:

                reference = bank.transfer_funds(
                    sender,
                    receiver,
                    amount
                )

                sender_balance = bank.get_account_details(
                    sender
                )["Balance"]

                receiver_balance = bank.get_account_details(
                    receiver
                )["Balance"]

            except (ValueError, OSError, UnicodeError, RuntimeError) as error:

                st.error(f"Transfer failed: {error}")

            else:

                st.success(
                    "Fund transfer completed successfully!"
                )

                st.write(
                    "**Transaction Reference:**",
                    reference
                )

                col1, col2 = st.columns(2)

                with col1:

                    st.metric(
                        "Sender Balance",
                        f"₹{sender_balance:,.2f}"
                    )

                with col2:

                    st.metric(
                        "Receiver Balance",
                        f"₹{receiver_balance:,.2f}"
                    )


# =============================================================
# 12. BALANCE ENQUIRY
# =============================================================

elif choice == "Balance Enquiry":

    st.title("💳 Balance Enquiry")

    st.caption(
        "Check the available balance of a bank account."
    )

    account_ids = bank.get_active_account_ids()

    if not account_ids:

        st.warning("No active accounts available.")

    else:

        account_number = st.selectbox(
            "Select Account Number",
            account_ids,
            key="balance_account"
        )

        if st.button(
            "Check Balance",
            type="primary",
            key="balance_button"
        ):

            try:

                details = bank.get_account_details(
                    account_number
                )

            except (ValueError, OSError, UnicodeError, RuntimeError) as error:

                st.error(f"Balance enquiry failed: {error}")

            else:

                st.success("Account details retrieved successfully.")

                st.write("### Account Information")

                st.write(details)

                st.metric(
                    "Available Balance",
                    f"₹{details['Balance']:,.2f}"
                )


# =============================================================
# 13. MINIMUM BALANCE VALIDATION
# =============================================================

elif choice == "Minimum Balance Validation":

    st.title("✅ Minimum Balance Validation")

    st.caption(
        "Verify whether an account maintains the required "
        "minimum balance."
    )

    account_ids = bank.get_active_account_ids()

    if not account_ids:

        st.warning("No active accounts available.")

    else:

        account_number = st.selectbox(
            "Select Account",
            account_ids,
            key="minimum_account"
        )

        if st.button(
            "Validate Balance",
            type="primary",
            key="minimum_button"
        ):

            try:

                details = bank.get_account_details(
                    account_number
                )

                balance = details["Balance"]

            except (ValueError, OSError, UnicodeError, RuntimeError) as error:

                st.error(f"Validation failed: {error}")

            else:

                st.write(
                    "**Required Minimum Balance:** ₹1,000.00"
                )

                st.metric(
                    "Current Balance",
                    f"₹{balance:,.2f}"
                )

                if balance >= 1000:

                    st.success(
                        "Minimum balance requirement is satisfied."
                    )

                else:

                    st.error(
                        "Account balance is below ₹1,000."
                    )


# =============================================================
# 14. TRANSACTION HISTORY
# =============================================================

elif choice == "Transaction History":

    st.title("📜 Transaction History")

    st.caption(
        "View the transaction records of an account."
    )

    account_ids = bank.get_all_account_ids()

    if not account_ids:

        st.warning("No accounts available.")

    else:

        account_number = st.selectbox(
            "Select Account Number",
            account_ids,
            key="history_account"
        )

        if st.button(
            "View Transaction History",
            type="primary",
            key="history_button"
        ):

            try:

                history, status = bank.get_transaction_history(
                    account_number
                )

            except (ValueError, OSError, UnicodeError, RuntimeError) as error:

                st.error(f"Unable to retrieve history: {error}")

            else:

                st.write(
                    f"**Account Status:** {status}"
                )

                if history:

                    st.subheader("Transaction Records")

                    for index, transaction in enumerate(
                        history,
                        start=1
                    ):

                        with st.container(border=True):

                            st.write(
                                f"**Transaction {index}**"
                            )

                            st.write(transaction)

                else:

                    st.info(
                        "No transactions found for this account."
                    )


# =============================================================
# 15. ACCOUNT CLOSURE
# =============================================================

elif choice == "Account Closure":

    st.title("🔒 Account Closure")

    st.caption(
        "Close an active account and process its simulated settlement."
    )

    account_ids = bank.get_active_account_ids()

    if not account_ids:

        st.warning(
            "No active accounts available to close."
        )

    else:

        account_number = st.selectbox(
            "Select Account to Close",
            account_ids,
            key="close_account"
        )

        try:

            details = bank.get_account_details(
                account_number
            )

            st.write("### Account Details")

            st.write(details)

        except (ValueError, OSError, UnicodeError, RuntimeError) as error:

            st.error(f"Unable to load account details: {error}")

        st.warning(
            "Closing an account will move its remaining "
            "balance into a simulated settlement."
        )

        confirmation = st.checkbox(
            "I confirm that I want to close this account.",
            key="close_confirmation"
        )

        if st.button(
            "Close Account",
            type="primary",
            key="close_button"
        ):

            if not confirmation:

                st.error(
                    "Please confirm before closing the account."
                )

            else:

                try:

                    settlement = bank.close_account(
                        account_number
                    )

                except (ValueError, OSError, UnicodeError, RuntimeError) as error:

                    st.error(f"Account closure failed: {error}")

                else:

                    st.success(
                        "Account closed successfully!"
                    )

                    st.write(
                        "**Closed Account Number:**",
                        account_number
                    )

                    st.metric(
                        "Simulated Settlement Amount",
                        f"₹{settlement:,.2f}"
                    )

                    st.info(
                        "This is a simulated settlement "
                        "for an educational banking project."
                    )


# =============================================================
# END OF APPLICATION
# =============================================================
