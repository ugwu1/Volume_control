import streamlit as st

from currentaccount import CurrentAccount

st.set_page_config(page_title = "current account", layout = "centered")
current = CurrentAccount(200000)

with st.form("CURRENT_FORM"):
    st.title("Current Account")
    amount = st.number_input("Enter Amount")
    operations = st.selectbox("Withdraw", ("Withdraw"))
    submit = st.form_submit_button("Submit")

    if submit and operations == "Withdraw":
        with st.spinner("Processing..."):
            current.withdraw(5000)
print(current.balance)