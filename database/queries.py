"""
Database query functions for StockSwap
"""
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from database.models import User, Product, Transaction, Conversation, Message, Category
from auth.auth import hash_password, verify_password


# ==================== USER QUERIES ====================

def create_user(db: Session, email: str, password: str, company_name: str = None) -> User:
    """Create a new user"""
    db_user = User(
        email=email,
        password_hash=hash_password(password),
        company_name=company_name,
        role="both"
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_user_by_email(db: Session, email: str) -> User:
    """Get user by email"""
    return db.query(User).filter(User.email == email).first()


def get_user_by_id(db: Session, user_id: str) -> User:
    """Get user by ID"""
    return db.query(User).filter(User.id == user_id).first()


def authenticate_user(db: Session, email: str, password: str) -> User:
    """Authenticate user with email and password"""
    user = get_user_by_email(db, email)
    if user and verify_password(password, user.password_hash):
        return user
    return None


def update_user(db: Session, user_id: str, **kwargs) -> User:
    """Update user information"""
    user = get_user_by_id(db, user_id)
    if user:
        for key, value in kwargs.items():
            if hasattr(user, key):
                setattr(user, key, value)
        user.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(user)
    return user


# ==================== PRODUCT QUERIES ====================

def create_product(db: Session, seller_id: str, name: str, quantity: int, unit_price: float, **kwargs) -> Product:
    """Create a new product listing"""
    product = Product(
        seller_id=seller_id,
        name=name,
        quantity=quantity,
        unit_price=unit_price,
        **kwargs
    )
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


def get_product_by_id(db: Session, product_id: str) -> Product:
    """Get product by ID"""
    return db.query(Product).filter(Product.id == product_id).first()


def get_all_products(db: Session, skip: int = 0, limit: int = 20, status: str = "active") -> list:
    """Get all products with pagination"""
    query = db.query(Product).filter(Product.status == status)
    return query.offset(skip).limit(limit).all()


def search_products(db: Session, search_term: str, category_id: str = None, status: str = "active") -> list:
    """Search products by name or description"""
    query = db.query(Product).filter(
        and_(
            Product.status == status,
            or_(
                Product.name.ilike(f"%{search_term}%"),
                Product.description.ilike(f"%{search_term}%")
            )
        )
    )
    
    if category_id:
        query = query.filter(Product.category_id == category_id)
    
    return query.all()


def get_user_products(db: Session, user_id: str) -> list:
    """Get all products by a user"""
    return db.query(Product).filter(Product.seller_id == user_id).all()


def update_product(db: Session, product_id: str, **kwargs) -> Product:
    """Update product"""
    product = get_product_by_id(db, product_id)
    if product:
        for key, value in kwargs.items():
            if hasattr(product, key):
                setattr(product, key, value)
        product.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(product)
    return product


def delete_product(db: Session, product_id: str) -> bool:
    """Delete product"""
    product = get_product_by_id(db, product_id)
    if product:
        db.delete(product)
        db.commit()
        return True
    return False


# ==================== CATEGORY QUERIES ====================

def get_all_categories(db: Session) -> list:
    """Get all categories"""
    return db.query(Category).all()


def get_category_by_id(db: Session, category_id: str) -> Category:
    """Get category by ID"""
    return db.query(Category).filter(Category.id == category_id).first()


# ==================== TRANSACTION QUERIES ====================

def create_transaction(db: Session, seller_id: str, buyer_id: str, product_id: str, quantity: int, total_price: float) -> Transaction:
    """Create a new transaction"""
    transaction = Transaction(
        seller_id=seller_id,
        buyer_id=buyer_id,
        product_id=product_id,
        quantity=quantity,
        total_price=total_price,
        status="pending"
    )
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction


def get_transaction_by_id(db: Session, transaction_id: str) -> Transaction:
    """Get transaction by ID"""
    return db.query(Transaction).filter(Transaction.id == transaction_id).first()


def get_user_transactions(db: Session, user_id: str) -> list:
    """Get transactions where user is buyer or seller"""
    return db.query(Transaction).filter(
        or_(
            Transaction.seller_id == user_id,
            Transaction.buyer_id == user_id
        )
    ).all()


def update_transaction_status(db: Session, transaction_id: str, status: str) -> Transaction:
    """Update transaction status"""
    transaction = get_transaction_by_id(db, transaction_id)
    if transaction:
        transaction.status = status
        if status == "completed":
            transaction.completed_at = datetime.utcnow()
        transaction.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(transaction)
    return transaction


# ==================== CONVERSATION & MESSAGE QUERIES ====================

def get_or_create_conversation(db: Session, seller_id: str, buyer_id: str) -> Conversation:
    """Get or create conversation between two users"""
    # Ensure consistent ordering
    if seller_id > buyer_id:
        seller_id, buyer_id = buyer_id, seller_id
    
    conversation = db.query(Conversation).filter(
        and_(
            Conversation.seller_id == seller_id,
            Conversation.buyer_id == buyer_id
        )
    ).first()
    
    if not conversation:
        conversation = Conversation(seller_id=seller_id, buyer_id=buyer_id)
        db.add(conversation)
        db.commit()
        db.refresh(conversation)
    
    return conversation


def get_conversation_by_id(db: Session, conversation_id: str) -> Conversation:
    """Get conversation by ID"""
    return db.query(Conversation).filter(Conversation.id == conversation_id).first()


def get_user_conversations(db: Session, user_id: str) -> list:
    """Get all conversations for a user"""
    return db.query(Conversation).filter(
        or_(
            Conversation.seller_id == user_id,
            Conversation.buyer_id == user_id
        )
    ).order_by(Conversation.last_message_at.desc()).all()


def add_message(db: Session, conversation_id: str, sender_id: str, content: str) -> Message:
    """Add a message to conversation"""
    message = Message(
        conversation_id=conversation_id,
        sender_id=sender_id,
        content=content
    )
    db.add(message)
    
    # Update conversation's last_message_at
    conversation = get_conversation_by_id(db, conversation_id)
    if conversation:
        conversation.last_message_at = datetime.utcnow()
    
    db.commit()
    db.refresh(message)
    return message


def get_conversation_messages(db: Session, conversation_id: str) -> list:
    """Get all messages in a conversation"""
    return db.query(Message).filter(Message.conversation_id == conversation_id).order_by(Message.created_at).all()
