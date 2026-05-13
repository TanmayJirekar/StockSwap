"""
Database initialization and session management
"""
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from database.models import Base, Category

# Database path - uses stockswap.db in project root
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "stockswap.db")
DATABASE_URL = f"sqlite:///{DB_PATH}"

# Create engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},  # Required for SQLite with threads
    echo=False
)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db():
    """Initialize database - create all tables"""
    Base.metadata.create_all(bind=engine)
    
    # Add default categories if they don't exist
    db = SessionLocal()
    try:
        # Check if categories already exist
        if db.query(Category).count() == 0:
            categories = [
                Category(name="Electronics", slug="electronics", description="Electronic devices and equipment"),
                Category(name="Textiles", slug="textiles", description="Fabric and textile products"),
                Category(name="Machinery", slug="machinery", description="Industrial machinery and equipment"),
                Category(name="Furniture", slug="furniture", description="Office and industrial furniture"),
                Category(name="Raw Materials", slug="raw-materials", description="Raw materials and supplies"),
                Category(name="Other", slug="other", description="Other products"),
            ]
            db.add_all(categories)
            db.commit()
    except Exception as e:
        db.rollback()
        print(f"Error initializing categories: {e}")
    finally:
        db.close()


def get_db() -> Session:
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_db_session() -> Session:
    """Get a single database session (for non-generator use)"""
    return SessionLocal()
