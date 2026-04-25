import streamlit as st
from app import Bank
bank = Bank()

st.set_page_config(page_title="Bank App", layout="centered")
st.title("🏦 Bank Management System")

menu = st.sidebar.selectbox(
    "Choose an option",
    ["Create Account", "Login"]
)

# ---------------- CREATE ACCOUNT ----------------
if menu == "Create Account":
    st.subheader("Create New Account")

    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1)
    email = st.text_input("Email")
    pin = st.text_input("4 Digit PIN", type="password")

    if st.button("Create Account"):
        success, result = bank.create_account(
            name, age, email, int(pin)
        )
        if success:
            st.success("Account Created Successfully 🎉")
            st.write("**Account Number:**", result["account_number"])
        else:
            st.error(result)

# ---------------- LOGIN ----------------
elif menu == "Login":
    st.subheader("Login")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Login"):
        user = bank.authenticate(acc, int(pin))
        if user:
            st.session_state.user = user
            st.success("Login successful")
        else:
            st.error("Invalid account number or PIN")

# ---------------- DASHBOARD ----------------
if "user" in st.session_state:
    user = st.session_state.user
    st.divider()
    st.subheader(f"Welcome {user['name']} 👋")

    st.write("**Balance:** ₹", user["balance"])

    action = st.selectbox(
        "Choose Action",
        ["Deposit", "Withdraw", "Delete Account"]
    )

    if action == "Deposit":
        amt = st.number_input("Amount", min_value=1)
        if st.button("Deposit"):
            if bank.deposit(user, amt):
                st.success("Money deposited successfully")
            else:
                st.error("Invalid amount")

    elif action == "Withdraw":
        amt = st.number_input("Amount", min_value=1)
        if st.button("Withdraw"):
            if bank.withdraw(user, amt):
                st.success("Money withdrawn successfully")
            else:
                st.error("Insufficient balance")

    elif action == "Delete Account":
        if st.button("Confirm Delete"):
            bank.delete_account(user)
            st.session_state.clear()
            st.success("Account deleted successfully")
