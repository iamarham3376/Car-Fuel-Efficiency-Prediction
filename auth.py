
import streamlit as st
from database import register_user, login_user


def signup():
    st.subheader("Create Your Account")

    name = st.text_input("Full Name", key="signup_name")
    email = st.text_input("Email Address", key="signup_email")
    password = st.text_input(
        "Password",
        type="password",
        key="signup_password"
    )
    confirm_password = st.text_input(
        "Confirm Password",
        type="password",
        key="confirm_password"
    )

    if st.button("Sign Up"):
        if not name or not email or not password or not confirm_password:
            st.error("Please fill in all fields.")

        elif "@" not in email or "." not in email:
            st.error("Please enter a valid email address.")

        elif len(password) < 8:
            st.error("Password must contain at least 8 characters.")

        elif password != confirm_password:
            st.error("Passwords do not match.")

        else:
            success, message = register_user(name, email, password)

            if success:
                st.success(message)
            else:
                st.error(message)


def login():
    st.subheader("Login to Your Account")

    email = st.text_input("Email Address", key="login_email")
    password = st.text_input(
        "Password",
        type="password",
        key="login_password"
    )

    if st.button("Login"):
        if not email or not password:
            st.error("Please enter your email and password.")

        elif login_user(email, password):
            st.session_state["logged_in"] = True
            st.session_state["user_email"] = email.lower()
            st.success("Login successful!")
            st.rerun()

        else:
            st.error("Incorrect email or password.")
