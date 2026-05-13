"""
Direct Messaging Page
"""
import streamlit as st
from datetime import datetime
from database.db import get_db_session, init_db
from database.queries import (
    get_user_conversations, get_conversation_by_id, 
    get_conversation_messages, add_message, get_user_by_id
)
from auth.auth import init_session_state, require_login, get_current_user_id

init_db()
init_session_state()

st.set_page_config(page_title="Messages - StockSwap", page_icon="💬")

require_login()

st.title("Direct Messages")

db = get_db_session()
user_id = get_current_user_id()

# Get all conversations for current user
conversations = get_user_conversations(db, user_id)

if not conversations:
    st.info("No conversations yet. Start messaging by clicking 'Message' on a product listing.")
else:
    # Two column layout: conversations list and chat
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Conversations")
        
        selected_conversation = None
        for conv in conversations:
            # Determine other person
            other_user_id = conv.buyer_id if conv.seller_id == user_id else conv.seller_id
            other_user = get_user_by_id(db, other_user_id)
            
            # Format last message time
            last_msg = "No messages"
            if conv.last_message_at:
                time_diff = datetime.utcnow() - conv.last_message_at
                if time_diff.days == 0:
                    last_msg = conv.last_message_at.strftime("%H:%M")
                else:
                    last_msg = conv.last_message_at.strftime("%m/%d")
            
            # Button for conversation
            if st.button(
                f"{other_user.company_name or other_user.email}\n{last_msg}",
                key=f"conv_{conv.id}",
                use_container_width=True,
                help=f"Click to open conversation with {other_user.email}"
            ):
                st.session_state.selected_conversation_id = conv.id
                st.rerun()
    
    with col2:
        # Determine which conversation to display
        if "selected_conversation_id" in st.session_state:
            conversation_id = st.session_state.selected_conversation_id
        else:
            # Default to first conversation
            conversation_id = conversations[0].id
        
        conversation = get_conversation_by_id(db, conversation_id)
        
        if conversation:
            # Determine other person
            other_user_id = conversation.buyer_id if conversation.seller_id == user_id else conversation.seller_id
            other_user = get_user_by_id(db, other_user_id)
            
            # Header
            st.subheader(f"Chat with {other_user.company_name or other_user.email}")
            st.caption(f"Email: {other_user.email}")
            
            st.divider()
            
            # Messages display
            messages = get_conversation_messages(db, conversation_id)
            
            if messages:
                for message in messages:
                    sender = get_user_by_id(db, message.sender_id)
                    is_own = message.sender_id == user_id
                    
                    if is_own:
                        # User's message (right aligned)
                        col1, col2 = st.columns([3, 1])
                        with col2:
                            with st.container(border=True):
                                st.write(f"**You** • {message.created_at.strftime('%H:%M')}")
                                st.write(message.content)
                    else:
                        # Other person's message (left aligned)
                        col1, col2 = st.columns([1, 3])
                        with col1:
                            with st.container(border=True):
                                st.write(f"**{sender.company_name or sender.email}** • {message.created_at.strftime('%H:%M')}")
                                st.write(message.content)
            else:
                st.info("No messages yet. Start the conversation!")
            
            st.divider()
            
            # Message input
            new_message = st.text_area(
                "Type your message",
                key="message_input",
                height=80,
                placeholder="Write your message here..."
            )
            
            col1, col2 = st.columns([4, 1])
            with col2:
                if st.button("Send", use_container_width=True, type="primary"):
                    if new_message.strip():
                        try:
                            add_message(db, conversation_id, user_id, new_message)
                            st.success("✓ Message sent!")
                            st.session_state.message_input = ""
                            st.rerun()
                        except Exception as e:
                            st.error(f"Error sending message: {str(e)}")
                    else:
                        st.warning("Message cannot be empty")

db.close()
