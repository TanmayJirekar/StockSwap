"""
Login and Sign Up Page
"""
import streamlit as st
from database.db import get_db_session, init_db
from database.queries import create_user, authenticate_user, get_user_by_email
from auth.auth import login_user, init_session_state, check_password_strength

init_db()
init_session_state()

st.set_page_config(page_title="Login - StockSwap", page_icon="🔐", layout="centered")

st.title("StockSwap")
st.subheader("B2B Dead Stock Exchange")

# Create tabs for login and signup
tab1, tab2 = st.tabs(["Login", "Sign Up"])

with tab1:
    st.write("Enter your credentials to login")
    
    email = st.text_input("Email", key="login_email", placeholder="your@email.com")
    password = st.text_input("Password", type="password", key="login_password", placeholder="••••••••")
    
    if st.button("Login", use_container_width=True, type="primary"):
        if not email or not password:
            st.error("Please enter both email and password")
        else:
            db = get_db_session()
            user = authenticate_user(db, email, password)
            db.close()
            
            if user:
                login_user(user.id, user.email, user.company_name)
                st.success("✓ Login successful!")
                st.balloons()
                st.switch_page("app.py")
            else:
                st.error("❌ Invalid email or password")

with tab2:
    st.write("Create a new account")
    
    email = st.text_input("Email", key="signup_email", placeholder="your@email.com")
    company_name = st.text_input("Company Name", key="company_name", placeholder="Your Company (optional)")
    password = st.text_input("Password", type="password", key="signup_password", placeholder="••••••••")
    password_confirm = st.text_input("Confirm Password", type="password", key="signup_confirm", placeholder="••••••••")
    
    # Password strength indicator
    if password:
        is_strong, message = check_password_strength(password)
        if is_strong:
            st.success(f"✓ {message}")
        else:
            st.warning(f"⚠ {message}")
    
    if st.button("Sign Up", use_container_width=True, type="primary"):
        # Validation
        errors = []
        
        if not email:
            errors.append("Email is required")
        elif "@" not in email:
            errors.append("Please enter a valid email")
        
        if not password:
            errors.append("Password is required")
        elif len(password) < 6:
            errors.append("Password must be at least 6 characters")
        
        if password != password_confirm:
            errors.append("Passwords don't match")
        
        if errors:
            for error in errors:
                st.error(error)
        else:
            db = get_db_session()
            
            # Check if email already exists
            existing_user = get_user_by_email(db, email)
            if existing_user:
                st.error("❌ Email already registered")
            else:
                try:
                    # Create new user
                    user = create_user(db, email, password, company_name)
                    db.close()
                    
                    st.success("✓ Account created successfully!")
                    st.info("You can now login with your credentials")
                    
                    # Auto-login
                    login_user(user.id, user.email, user.company_name)
                    st.balloons()
                    st.switch_page("app.py")
                except Exception as e:
                    st.error(f"❌ Error creating account: {str(e)}")
                finally:
                    if db:
                        db.close()

st.divider()
st.caption("StockSwap - Buy, Sell, and Exchange Dead Stock")
