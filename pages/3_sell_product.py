"""
Sell Product Page
"""
import streamlit as st
from database.db import get_db_session, init_db
from database.queries import create_product, get_all_categories
from auth.auth import init_session_state, require_login, get_current_user_id

init_db()
init_session_state()

st.set_page_config(page_title="Sell Product - StockSwap", page_icon="📝")

require_login()

st.title("List a New Product")
st.write("Sell your dead stock to interested buyers")

db = get_db_session()

# Get categories
categories = get_all_categories(db)
category_options = {cat.name: cat.id for cat in categories}

# Form
with st.form("product_form", border=False):
    col1, col2 = st.columns(2)
    
    with col1:
        name = st.text_input("Product Name*", placeholder="e.g., Electronics Inventory")
        unit_price = st.number_input("Price per Unit ($)*", min_value=0.01, step=0.01, format="%.2f")
    
    with col2:
        quantity = st.number_input("Quantity Available*", min_value=1, step=1, value=1)
        condition = st.selectbox(
            "Condition*",
            options=["new", "excellent", "good", "fair", "for_parts"],
            format_func=str.title
        )
    
    category = st.selectbox(
        "Category*",
        options=category_options.keys(),
        index=0
    )
    
    description = st.text_area(
        "Product Description",
        placeholder="Describe your product, condition, usage history, etc.",
        height=120
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        location = st.text_input("Location", placeholder="City, State or Region")
    
    with col2:
        negotiable = st.checkbox("Price is Negotiable")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        submit = st.form_submit_button("📝 List Product", use_container_width=True, type="primary")
    
    with col2:
        st.form_submit_button("Clear Form", use_container_width=True)
    
    if submit:
        # Validation
        errors = []
        
        if not name:
            errors.append("Product name is required")
        if unit_price <= 0:
            errors.append("Price must be greater than 0")
        if quantity <= 0:
            errors.append("Quantity must be greater than 0")
        
        if errors:
            for error in errors:
                st.error(error)
        else:
            try:
                # Create product
                user_id = get_current_user_id()
                product = create_product(
                    db,
                    seller_id=user_id,
                    name=name,
                    quantity=quantity,
                    unit_price=unit_price,
                    condition=condition,
                    category_id=category_options.get(category),
                    description=description,
                    location=location,
                    negotiable=negotiable,
                    status="active"
                )
                
                st.success(f"✓ Product '{name}' listed successfully!")
                st.balloons()
                
                st.info("""
                Your product is now live on StockSwap. 
                Interested buyers can:
                - View your product details
                - Message you directly
                - Request to purchase
                
                Check the Messages section to track inquiries.
                """)
                
                # Redirect after 2 seconds
                st.session_state.show_redirect = True
                
            except Exception as e:
                st.error(f"Error listing product: {str(e)}")

if st.session_state.get("show_redirect"):
    st.switch_page("pages/2_browse_products.py")

st.divider()

# Tips section
with st.expander("💡 Tips for Selling", expanded=False):
    st.write("""
    ### How to Sell Successfully on StockSwap
    
    1. **Clear Description**: Include details about the product's condition, usage history, and specifications
    2. **Accurate Pricing**: Research similar products to set competitive prices
    3. **Be Responsive**: Reply to buyer inquiries quickly to close deals faster
    4. **Negotiable Pricing**: Consider making your price negotiable to attract more buyers
    5. **Multiple Photos**: If possible, add multiple photos showing different angles
    6. **Honest About Condition**: Be truthful about product condition to build trust
    """)

db.close()
