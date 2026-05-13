"""
Authentication utilities for StockSwap
"""
import bcrypt
import streamlit as st


def hash_password(password: str) -> str:
    """Hash a password using bcrypt"""
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')


def verify_password(password: str, password_hash: str) -> bool:
    """Verify a password against its hash"""
    try:
        return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))
    except Exception:
        return False


def check_password_strength(password: str) -> tuple[bool, str]:
    """Check if password is strong enough"""
    if len(password) < 6:
        return False, "Password must be at least 6 characters"
    if not any(c.isupper() for c in password):
        return False, "Password must contain at least one uppercase letter"
    if not any(c.isdigit() for c in password):
        return False, "Password must contain at least one digit"
    return True, "Password is strong"


def init_session_state():
    """Initialize session state for authentication"""
    if "user_id" not in st.session_state:
        st.session_state.user_id = None
    if "user_email" not in st.session_state:
        st.session_state.user_email = None
    if "user_name" not in st.session_state:
        st.session_state.user_name = None
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False


def login_user(user_id: str, email: str, company_name: str = None):
    """Set user as logged in"""
    st.session_state.user_id = user_id
    st.session_state.user_email = email
    st.session_state.user_name = company_name or email.split("@")[0]
    st.session_state.logged_in = True


def logout_user():
    """Logout user"""
    st.session_state.user_id = None
    st.session_state.user_email = None
    st.session_state.user_name = None
    st.session_state.logged_in = False


def is_logged_in() -> bool:
    """Check if user is logged in"""
    return st.session_state.get("logged_in", False)


def get_current_user_id() -> str:
    """Get current user ID"""
    return st.session_state.get("user_id")


def get_current_user_email() -> str:
    """Get current user email"""
    return st.session_state.get("user_email")


def require_login():
    """Require user to be logged in (redirect to login if not)"""
    if not is_logged_in():
        st.warning("Please login first")
        st.switch_page("pages/1_login.py")
