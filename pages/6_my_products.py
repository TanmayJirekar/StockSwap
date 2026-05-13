"""
My Products/Inventory Page
"""
import streamlit as st
from database.db import get_db_session, init_db
from database.queries import get_user_products, get_product_by_id, update_product, delete_product, get_user_by_id
from auth.auth import init_session_state, require_login, get_current_user_id

init_db()
init_session_state()

st.set_page_config(page_title="My Products - StockSwap", page_icon="📦")

require_login()

st.title("My Product Listings")

db = get_db_session()
user_id = get_current_user_id()

# Get user's products
products = get_user_products(db, user_id)

if not products:
    st.info("You haven't listed any products yet. Click 'Sell' to list your first product!")
    if st.button("📝 List a Product", use_container_width=True):
        st.switch_page("pages/3_sell_product.py")
else:
    # Summary stats
    col1, col2, col3 = st.columns(3)
    
    active_products = [p for p in products if p.status == "active"]
    sold_products = [p for p in products if p.status == "sold"]
    
    with col1:
        st.metric("Total Listings", len(products))
    with col2:
        st.metric("Active Products", len(active_products))
    with col3:
        total_value = sum(p.unit_price * p.quantity for p in active_products)
        st.metric("Inventory Value", f"${total_value:,.2f}")
    
    st.divider()
    
    # Product management section
    st.subheader("Manage Your Products")
    
    # Filter tabs
    tab1, tab2, tab3 = st.tabs(["Active", "Sold", "Archived"])
    
    with tab1:
        st.write(f"**{len(active_products)} active products**")
        
        for product in active_products:
            with st.container(border=True):
                col1, col2, col3 = st.columns([2, 1, 1])
                
                with col1:
                    st.subheader(product.name, divider="blue")
                    st.write(f"**Price:** ${product.unit_price}/unit | **Qty:** {product.quantity}")
                    st.write(f"**Condition:** {product.condition.title()}")
                    if product.description:
                        st.caption(f"{product.description[:100]}...")
                
                with col2:
                    st.write(f"**Status:** ✓ Active")
                    
                    # Get transaction count for this product
                    from database.models import Transaction
                    trans_count = db.query(Transaction).filter_by(product_id=product.id).count()
                    st.write(f"**Inquiries:** {trans_count}")
                
                with col3:
                    if st.button("✏️ Edit", key=f"edit_{product.id}", use_container_width=True):
                        st.session_state.edit_product_id = product.id
                    
                    if st.button("❌ Delete", key=f"del_{product.id}", use_container_width=True):
                        if delete_product(db, product.id):
                            st.success("Product deleted")
                            st.rerun()
                
                # Edit form
                if st.session_state.get("edit_product_id") == product.id:
                    st.divider()
                    with st.form(f"edit_form_{product.id}"):
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            name = st.text_input("Product Name", value=product.name)
                            unit_price = st.number_input("Price per Unit", value=product.unit_price, step=0.01)
                        
                        with col2:
                            quantity = st.number_input("Quantity", value=product.quantity, step=1)
                            status = st.selectbox(
                                "Status",
                                ["active", "sold", "archived"],
                                index=0 if product.status == "active" else (1 if product.status == "sold" else 2)
                            )
                        
                        description = st.text_area("Description", value=product.description or "")
                        location = st.text_input("Location", value=product.location or "")
                        negotiable = st.checkbox("Price Negotiable", value=product.negotiable)
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            if st.form_submit_button("Save Changes", use_container_width=True, type="primary"):
                                update_product(
                                    db,
                                    product.id,
                                    name=name,
                                    unit_price=unit_price,
                                    quantity=quantity,
                                    status=status,
                                    description=description,
                                    location=location,
                                    negotiable=negotiable
                                )
                                st.success("✓ Product updated!")
                                st.session_state.edit_product_id = None
                                st.rerun()
                        
                        with col2:
                            if st.form_submit_button("Cancel", use_container_width=True):
                                st.session_state.edit_product_id = None
                                st.rerun()
    
    with tab2:
        sold_products = [p for p in products if p.status == "sold"]
        st.write(f"**{len(sold_products)} sold products**")
        
        if sold_products:
            for product in sold_products:
                with st.container(border=True):
                    st.write(f"**{product.name}** - ✓ SOLD")
                    st.write(f"${product.unit_price}/unit | {product.quantity} units")
                    
                    from database.models import Transaction
                    trans = db.query(Transaction).filter_by(product_id=product.id).first()
                    if trans:
                        st.caption(f"Sold on {trans.completed_at.strftime('%B %d, %Y') if trans.completed_at else 'Pending'}")
        else:
            st.info("No sold products yet")
    
    with tab3:
        archived_products = [p for p in products if p.status == "archived"]
        st.write(f"**{len(archived_products)} archived products**")
        
        if archived_products:
            for product in archived_products:
                with st.container(border=True):
                    st.write(f"**{product.name}** - 📦 Archived")
                    st.write(f"${product.unit_price}/unit | {product.quantity} units")
        else:
            st.info("No archived products")
    
    st.divider()
    
    if st.button("📝 List Another Product", use_container_width=True):
        st.switch_page("pages/3_sell_product.py")

db.close()
