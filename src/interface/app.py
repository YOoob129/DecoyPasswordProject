
import streamlit as st

from src.auth.honeyword_authentication import (
    initialize_system,
    register_honeyword_user,
    login_honeyword_user
)

st.set_page_config(
    page_title="Decoy Authentication System",
    page_icon="🔐",
    layout="wide"
)

initialize_system()

st.title("🔐 Decoy Password Authentication System")
st.caption("MSc Cyber Security Research Project")

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Select a page",
    ["Home", "Register", "Login", "About"]
)

if page == "Home":
    st.subheader("System Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Authentication System", "Active")
    col2.metric("Password Hashing", "Argon2")
    col3.metric("Honeychecker", "Enabled")

    st.info(
        "This system uses honeywords and a separate "
        "Honeychecker service to detect suspicious authentication."
    )

    st.subheader("Available Features")

    st.write("- User registration")
    st.write("- Password authentication")
    st.write("- Honeyword attack detection")
    st.write("- Honeychecker verification")

elif page == "Register":
    st.subheader("Create a New Account")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Register Account"):
        if not username or not password:
            st.warning("Please enter both username and password.")
        else:
            try:
                success = register_honeyword_user(username, password)

                if success:
                    st.success("Account registered successfully!")
                    st.info("Your password candidates have been stored.")
                else:
                    st.error("Registration failed. Username may already exist.")

            except Exception:
                st.error(
                    "Registration failed. Check that the Honeychecker "
                    "service is running."
                )

elif page == "Login":
    st.subheader("User Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if not username or not password:
            st.warning("Please enter your username and password.")
        else:
            try:
                result = login_honeyword_user(username, password)

                if result == "AUTHENTICATED":
                    st.success("Authentication successful!")

                elif result == "HONEYWORD_DETECTED":
                    st.error("SECURITY ALERT: Honeyword detected!")

                elif result == "INVALID_CREDENTIALS":
                    st.error("Invalid username or password.")

                elif result == "HONEY_CHECKER_UNAVAILABLE":
                    st.error("Honeychecker service is unavailable.")

                else:
                    st.error("Authentication system error.")

            except Exception:
                st.error("An unexpected authentication error occurred.")

elif page == "About":
    st.subheader("About This Research")

    st.write(
        """
        **Research title:**

        Design and Evaluation of a Decoy Password-Based Authentication
        System for Detecting Credential Database Compromise.

        **Main security mechanisms:**

        - Argon2 password hashing
        - Honeyword generation
        - Separate Honeychecker verification
        - Credential database theft simulation
        """
    )
