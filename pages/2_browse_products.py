"""
Browse Products Page
"""
import streamlit as st
from database.db import get_db_session, init_db
from database.queries import get_all_products, search_products, get_all_categories, get_product_by_id, get_user_by_id, get_or_create_conversation
from auth.auth import init_session_state, is_logged_in, get_current_user_id, require_login

init_db()
init_session_state()

st.set_page_config(page_title="Browse Products - StockSwap", page_icon="🛒")

require_login()

st.title("Browse Products")

db = get_db_session()

# Sidebar filters
with st.sidebar:
    st.subheader("Filters")
    
    search_term = st.text_input("Search", placeholder="Search products...")
    
    categories = get_all_categories(db)
    category_options = {cat.name: cat.id for cat in categories}
    selected_category = st.selectbox(
        "Category",
        options=["All"] + list(category_options.keys()),
        index=0
    )
    
    price_range = st.slider("Price Range (per unit)", min_value=0, max_value=10000, value=(0, 10000), step=100)
    
    condition = st.selectbox(
        "Condition",
        options=["All", "New", "Excellent", "Good", "Fair", "For Parts"],
        index=0
    )

# Get products based on filters
if search_term:
    category_id = category_options.get(selected_category) if selected_category != "All" else None
    products = search_products(db, search_term, category_id)
else:
    products = get_all_products(db, limit=100)

# Apply price filter
min_price, max_price = price_range
products = [p for p in products if min_price <= p.unit_price <= max_price]

# Apply condition filter
if condition != "All":
    condition_map = {
        "New": "new",
        "Excellent": "excellent",
        "Good": "good",
        "Fair": "fair",
        "For Parts": "for_parts"
    }
    products = [p for p in products if p.condition == condition_map.get(condition)]

# Display products
if products:
    st.write(f"**Found {len(products)} products**")
    st.divider()
    
    # Display in grid
    cols = st.columns(3)
    for idx, product in enumerate(products):
        with cols[idx % 3]:
            with st.container(border=True):
                # Product header
                seller = get_user_by_id(db, product.seller_id)
                
                st.subheader(product.name, divider="blue")
                
                # Price
                st.write(f"**Price:** ${product.unit_price} per unit")
                
                # Quantity
                st.write(f"**Available:** {product.quantity} units")
                
                # Condition
                condition_emoji = {
                    "new": "✨",
                    "excellent": "⭐",
                    "good": "👍",
                    "fair": "📦",
                    "for_parts": "🔧"
                }
                st.write(f"**Condition:** {condition_emoji.get(product.condition, '')} {product.condition.title()}")
                
                # Location
                if product.location:
                    st.write(f"**Location:** {product.location}")
                
                # Seller info
                st.caption(f"By: {seller.company_name or seller.email}")
                
                # Description (truncated)
                if product.description:
                    st.caption(f"{product.description[:100]}...")
                
                st.divider()
                
                # Action buttons
                current_user_id = get_current_user_id()
                
                if product.seller_id == current_user_id:
                    st.info("Your listing")
                else:
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        if st.button("View Details", key=f"details_{product.id}", use_container_width=True):
                            st.session_state.selected_product_id = product.id
                            st.rerun()
                    
                    with col2:
                        if st.button("Message", key=f"msg_{product.id}", use_container_width=True):
                            # Create conversation and redirect
                            conversation = get_or_create_conversation(db, seller.id, current_user_id)
                            st.session_state.selected_conversation_id = conversation.id
                            st.switch_page("pages/4_messages.py")
    
    # Product detail modal
    if "selected_product_id" in st.session_state and st.session_state.selected_product_id:
        product = get_product_by_id(db, st.session_state.selected_product_id)
        if product:
            st.divider()
            st.subheader(f"Product Details: {product.name}")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write(f"**Price:** ${product.unit_price}/unit")
                st.write(f"**Available:** {product.quantity} units")
                st.write(f"**Condition:** {product.condition.title()}")
                st.write(f"**Location:** {product.location or 'Not specified'}")
                st.write(f"**Negotiable:** {'Yes' if product.negotiable else 'No'}")
            
            with col2:
                seller = get_user_by_id(db, product.seller_id)
                st.write(f"**Seller:** {seller.company_name or seller.email}")
                st.write(f"**Email:** {seller.email}")
                if seller.phone:
                    st.write(f"**Phone:** {seller.phone}")
                if seller.location:
                    st.write(f"**Location:** {seller.location}")
            
            if product.description:
                st.write(f"**Description:**\n{product.description}")
            
            st.divider()
            
            # Action buttons
            current_user_id = get_current_user_id()
            if product.seller_id != current_user_id:
                quantity = st.number_input("Quantity", min_value=1, max_value=product.quantity, value=1)
                
                col1, col2 = st.columns(2)
                with col1:
                    if st.button("Message Seller", use_container_width=True):
                        conversation = get_or_create_conversation(db, seller.id, current_user_id)
                        st.session_state.selected_conversation_id = conversation.id
                        st.switch_page("pages/4_messages.py")
                
                with col2:
                    if st.button("Request Purchase", use_container_width=True):
                        st.info(f"Purchase request for {quantity} units will be created. Please message the seller to confirm.")
            
            if st.button("Close Details", use_container_width=True):
                st.session_state.selected_product_id = None
                st.rerun()
else:
    st.info("No products found. Try adjusting your filters or search term.")

st.divider()
st.caption("Browse dead stock from sellers across the platform")

db.close()
