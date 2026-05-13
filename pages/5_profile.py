"""
User Profile Page
"""
import streamlit as st
from database.db import get_db_session, init_db
from database.queries import get_user_by_id, update_user
from auth.auth import init_session_state, require_login, get_current_user_id

init_db()
init_session_state()

st.set_page_config(page_title="Profile - StockSwap", page_icon="👤")

require_login()

st.title("My Profile")

db = get_db_session()
user_id = get_current_user_id()
user = get_user_by_id(db, user_id)

if user:
    # Display user information
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.write("### Profile Info")
        st.write(f"**User ID:** {user.id[:8]}...")
        st.write(f"**Member Since:** {user.created_at.strftime('%B %Y')}")
    
    with col2:
        st.write("### Account Stats")
        from database.models import Product, Transaction
        
        product_count = db.query(Product).filter_by(seller_id=user_id).count()
        sale_count = db.query(Transaction).filter_by(seller_id=user_id).count()
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Products Listed", product_count)
        with col2:
            st.metric("Sales Completed", sale_count)
    
    st.divider()
    
    # Edit profile form
    st.subheader("Edit Profile")
    
    with st.form("profile_form"):
        email = st.text_input("Email", value=user.email, disabled=True, help="Cannot be changed")
        
        company_name = st.text_input(
            "Company Name",
            value=user.company_name or "",
            placeholder="Your company name"
        )
        
        location = st.text_input(
            "Location",
            value=user.location or "",
            placeholder="City, State or Region"
        )
        
        phone = st.text_input(
            "Phone Number",
            value=user.phone or "",
            placeholder="(123) 456-7890"
        )
        
        role = st.selectbox(
            "Primary Role",
            options=["both", "seller", "buyer"],
            index=0 if user.role == "both" else (1 if user.role == "seller" else 2),
            format_func=lambda x: "Buyer & Seller" if x == "both" else x.title()
        )
        
        if st.form_submit_button("Save Changes", type="primary", use_container_width=True):
            try:
                update_user(
                    db,
                    user_id,
                    company_name=company_name,
                    location=location,
                    phone=phone,
                    role=role
                )
                st.success("✓ Profile updated successfully!")
                st.rerun()
            except Exception as e:
                st.error(f"Error updating profile: {str(e)}")
    
    st.divider()
    
    # Password change section
    with st.expander("🔐 Change Password"):
        with st.form("password_form"):
            old_password = st.text_input("Current Password", type="password")
            new_password = st.text_input("New Password", type="password")
            confirm_password = st.text_input("Confirm Password", type="password")
            
            if st.form_submit_button("Update Password", type="primary", use_container_width=True):
                from auth.auth import verify_password, hash_password
                
                # Verify old password
                if not verify_password(old_password, user.password_hash):
                    st.error("Current password is incorrect")
                elif new_password != confirm_password:
                    st.error("New passwords don't match")
                elif len(new_password) < 6:
                    st.error("New password must be at least 6 characters")
                else:
                    try:
                        update_user(db, user_id, password_hash=hash_password(new_password))
                        st.success("✓ Password updated successfully!")
                    except Exception as e:
                        st.error(f"Error updating password: {str(e)}")
    
    st.divider()
    
    # Account actions
    st.subheader("Account Actions")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📦 View My Products", use_container_width=True):
            st.switch_page("pages/6_my_products.py")
    
    with col2:
        if st.button("💬 My Messages", use_container_width=True):
            st.switch_page("pages/4_messages.py")
    
    if st.button("❌ Delete Account", use_container_width=True):
        st.warning("⚠️ This action cannot be undone. All your data will be deleted.")
        if st.checkbox("I understand the consequences"):
            if st.button("Confirm Delete", use_container_width=True, type="secondary"):
                try:
                    # Delete user (this will cascade delete all related data)
                    db.delete(user)
                    db.commit()
                    
                    # Logout
                    from auth.auth import logout_user
                    logout_user()
                    
                    st.success("Account deleted")
                    st.switch_page("pages/1_login.py")
                except Exception as e:
                    st.error(f"Error deleting account: {str(e)}")

else:
    st.error("User not found")

db.close()
