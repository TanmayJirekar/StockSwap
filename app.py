"""
StockSwap - B2B Dead Stock Exchange Platform
Main Streamlit Application
"""
import streamlit as st
from database.db import init_db
from auth.auth import init_session_state, is_logged_in, get_current_user_id, get_current_user_email
from database.db import get_db_session
from database.queries import get_user_by_id, get_all_products, get_user_conversations

# Page config
st.set_page_config(
    page_title="StockSwap - B2B Dead Stock Exchange",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize database on first run
init_db()

# Initialize session state
init_session_state()

# Sidebar navigation
with st.sidebar:
    st.image("https://via.placeholder.com/200x50?text=StockSwap", use_column_width=True)
    st.title("StockSwap")
    st.write("B2B Dead Stock Exchange Platform")
    
    st.divider()
    
    if is_logged_in():
        user_id = get_current_user_id()
        user_email = get_current_user_email()
        db = get_db_session()
        user = get_user_by_id(db, user_id)
        db.close()
        
        st.success(f"✓ Logged in as {user_email}")
        if user and user.company_name:
            st.caption(f"Company: {user.company_name}")
        
        st.divider()
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🏠 Home", use_container_width=True):
                st.switch_page("app.py")
        with col2:
            if st.button("🛒 Browse", use_container_width=True):
                st.switch_page("pages/2_browse_products.py")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📝 Sell", use_container_width=True):
                st.switch_page("pages/3_sell_product.py")
        with col2:
            if st.button("💬 Messages", use_container_width=True):
                st.switch_page("pages/4_messages.py")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("👤 Profile", use_container_width=True):
                st.switch_page("pages/5_profile.py")
        with col2:
            if st.button("📊 My Sales", use_container_width=True):
                st.switch_page("pages/6_my_products.py")
        
        st.divider()
        
        if st.button("🚪 Logout", use_container_width=True):
            from auth.auth import logout_user
            logout_user()
            st.rerun()
    else:
        if st.button("🔐 Login", use_container_width=True):
            st.switch_page("pages/1_login.py")
        if st.button("📝 Sign Up", use_container_width=True):
            st.switch_page("pages/1_login.py")

# Main content
if is_logged_in():
    st.title("Welcome to StockSwap! 👋")
    
    user_id = get_current_user_id()
    db = get_db_session()
    user = get_user_by_id(db, user_id)
    
    # Dashboard
    col1, col2, col3 = st.columns(3)
    
    with col1:
        products = db.query(__import__('database.models', fromlist=['Product']).Product).filter_by(seller_id=user_id).count()
        st.metric("My Listings", products)
    
    with col2:
        from database.models import Transaction
        sales = db.query(Transaction).filter_by(seller_id=user_id).count()
        st.metric("Total Sales", sales)
    
    with col3:
        from database.models import Conversation
        conversations = db.query(Conversation).filter(
            (Conversation.seller_id == user_id) | (Conversation.buyer_id == user_id)
        ).count()
        st.metric("Active Conversations", conversations)
    
    st.divider()
    
    # Recent products
    st.subheader("Recent Products on StockSwap")
    
    all_products = get_all_products(db, limit=6)
    
    if all_products:
        cols = st.columns(3)
        for idx, product in enumerate(all_products):
            with cols[idx % 3]:
                with st.container(border=True):
                    st.write(f"**{product.name}**")
                    st.write(f"💰 ${product.unit_price} per unit")
                    st.write(f"📦 Qty: {product.quantity}")
                    st.write(f"📍 {product.location or 'No location'}")
                    seller = get_user_by_id(db, product.seller_id)
                    st.caption(f"By: {seller.company_name or seller.email}")
                    
                    if product.seller_id != user_id:
                        if st.button("View Details", key=f"view_{product.id}"):
                            st.session_state.selected_product_id = product.id
                            st.switch_page("pages/2_browse_products.py")
    else:
        st.info("No products available yet. Be the first to list!")
    
    st.divider()
    
    # Quick tips
    st.subheader("Quick Tips")
    col1, col2 = st.columns(2)
    with col1:
        st.info("📝 **List Products**: Click 'Sell' to list your dead stock")
    with col2:
        st.info("💬 **Message Sellers**: Use the Messages section to negotiate")
    
    db.close()
else:
    st.title("Welcome to StockSwap! 📦")
    st.subheader("B2B Dead Stock Exchange Platform")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.info("""
        ### Buy Dead Stock
        - Browse products from multiple sellers
        - Negotiate directly with sellers
        - Complete transactions safely
        - Track your purchases
        """)
    
    with col2:
        st.info("""
        ### Sell Dead Stock
        - List your dead stock for free
        - Connect with active buyers
        - Manage multiple listings
        - Track your sales
        """)
    
    st.divider()
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔐 Login to Your Account", use_container_width=True):
            st.switch_page("pages/1_login.py")
    with col2:
        if st.button("📝 Create New Account", use_container_width=True):
            st.switch_page("pages/1_login.py")
    
    st.divider()
    
    st.subheader("Why StockSwap?")
    st.write("""
    - **Free to Use**: No fees for listing or browsing
    - **Easy Communication**: Direct messaging with buyers and sellers
    - **Secure Transactions**: Track all your purchases and sales
    - **Quick Setup**: Create an account in seconds
    - **Wide Reach**: Connect with businesses nationwide
    """)
