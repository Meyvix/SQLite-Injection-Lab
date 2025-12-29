import sqlite3
import hashlib
import os
import logging
from datetime import datetime
from contextlib import contextmanager
import json
from pathlib import Path

class AdvancedDatabaseManager:
    def __init__(self, db_path=None):
        if db_path is None:
            base_dir = Path(__file__).parent.parent
            self.db_path = str(base_dir / 'database' / 'app.db')
        else:
            self.db_path = db_path
        
        print(f"Database path: {self.db_path}")
        self.init_logger()
        self.setup_database()
    
    def init_logger(self):
        """Initialize logging system"""
        base_dir = Path(__file__).parent.parent
        log_dir = base_dir / 'logs'
        log_dir.mkdir(exist_ok=True)
        
        self.logger = logging.getLogger('SQLiteLab')
        self.logger.setLevel(logging.DEBUG)
        
        # File handler
        log_file = log_dir / 'database.log'
        fh = logging.FileHandler(log_file, encoding='utf-8')
        fh.setLevel(logging.DEBUG)
        
        # Console handler
        ch = logging.StreamHandler()
        ch.setLevel(logging.INFO)
        
        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        fh.setFormatter(formatter)
        ch.setFormatter(formatter)
        
        self.logger.addHandler(fh)
        self.logger.addHandler(ch)
    
    def setup_database(self):
        """Create advanced database structure"""
        db_dir = Path(self.db_path).parent
        db_dir.mkdir(exist_ok=True)
        
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Drop existing tables for clean setup
            cursor.execute("DROP TABLE IF EXISTS users")
            cursor.execute("DROP TABLE IF EXISTS audit_log")
            cursor.execute("DROP TABLE IF EXISTS products")
            cursor.execute("DROP TABLE IF EXISTS orders")
            cursor.execute("DROP TABLE IF EXISTS sql_log")
            cursor.execute("DROP TABLE IF EXISTS suspicious_ips")
            
            # Users table with security features
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username VARCHAR(50) UNIQUE NOT NULL,
                    email VARCHAR(100) UNIQUE NOT NULL,
                    password_hash VARCHAR(255) NOT NULL,
                    salt VARCHAR(50) NOT NULL,
                    role VARCHAR(20) DEFAULT 'user',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    last_login TIMESTAMP,
                    failed_attempts INTEGER DEFAULT 0,
                    is_locked BOOLEAN DEFAULT 0,
                    session_token VARCHAR(255),
                    two_factor_secret VARCHAR(32),
                    must_change_password BOOLEAN DEFAULT 0
                )
            ''')
            
            # Audit log table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS audit_log (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER,
                    action_type VARCHAR(50),
                    description TEXT,
                    ip_address VARCHAR(45),
                    user_agent TEXT,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id)
                )
            ''')
            
            # Products table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS products (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name VARCHAR(100) NOT NULL,
                    description TEXT,
                    price DECIMAL(10, 2) NOT NULL,
                    stock INTEGER DEFAULT 0,
                    category VARCHAR(50),
                    created_by INTEGER,
                    is_active BOOLEAN DEFAULT 1,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (created_by) REFERENCES users(id)
                )
            ''')
            
            # Orders table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS orders (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER,
                    product_id INTEGER,
                    quantity INTEGER,
                    total_price DECIMAL(10, 2),
                    status VARCHAR(20) DEFAULT 'pending',
                    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    notes TEXT,
                    FOREIGN KEY (user_id) REFERENCES users(id),
                    FOREIGN KEY (product_id) REFERENCES products(id)
                )
            ''')
            
            # SQL query log table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS sql_log (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    query TEXT NOT NULL,
                    parameters TEXT,
                    user_id INTEGER,
                    ip_address VARCHAR(45),
                    execution_time REAL,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    is_malicious BOOLEAN DEFAULT 0
                )
            ''')
            
            # Suspicious IPs table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS suspicious_ips (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ip_address VARCHAR(45) UNIQUE NOT NULL,
                    attempt_count INTEGER DEFAULT 1,
                    last_attempt TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    is_blocked BOOLEAN DEFAULT 0,
                    block_reason TEXT
                )
            ''')
            
            # Insert sample data
            self.insert_sample_data(cursor)
            
            conn.commit()
            self.logger.info("Database created with advanced structure")
            
            # Show created tables
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
            tables = cursor.fetchall()
            print("\nCreated tables:")
            for table in tables:
                print(f"  • {table[0]}")
    
    def insert_sample_data(self, cursor):
        """Insert realistic sample data"""
        
        # Sample users (simple passwords for testing)
        users = [
            ("admin", "admin@example.com", self.hash_password("Admin123"), "admin"),
            ("user1", "user1@example.com", self.hash_password("User123"), "user"),
            ("test", "test@example.com", self.hash_password("Test123"), "user"),
            ("alice", "alice@example.com", self.hash_password("Alice123"), "user"),
            ("bob", "bob@example.com", self.hash_password("Bob123"), "moderator")
        ]
        
        for username, email, password_hash, role in users:
            try:
                cursor.execute('''
                    INSERT INTO users 
                    (username, email, password_hash, salt, role) 
                    VALUES (?, ?, ?, ?, ?)
                ''', (username, email, password_hash, "salt123", role))
                print(f"  User created: {username}")
            except sqlite3.IntegrityError:
                print(f"  User {username} already exists")
        
        # Sample products
        products = [
            ("Dell XPS Laptop", "Powerful laptop for developers", 2500.00, 15, "Electronics"),
            ("Clean Code Book", "Programming best practices book", 45.99, 100, "Books"),
            ("Sony Headphones", "High-quality noise-canceling headphones", 299.99, 30, "Electronics"),
            ("Python Course", "Complete Python programming course", 199.99, 50, "Education"),
            ("Logitech Mouse", "Professional gaming mouse", 89.99, 75, "Electronics")
        ]
        
        for name, description, price, stock, category in products:
            cursor.execute('''
                INSERT INTO products (name, description, price, stock, category)
                VALUES (?, ?, ?, ?, ?)
            ''', (name, description, price, stock, category))
            print(f"  Product created: {name}")
    
    def hash_password(self, password):
        """Simple hash for testing"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    @contextmanager
    def get_connection(self):
        """Database connection context manager"""
        conn = sqlite3.connect(self.db_path)
        conn.execute("PRAGMA foreign_keys = ON")
        conn.row_factory = sqlite3.Row
        try:
            yield conn
        except Exception as e:
            self.logger.error(f"Database error: {e}")
            conn.rollback()
            raise
        finally:
            conn.close()
    
    def test_connection(self):
        """Test database connection"""
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT sqlite_version()")
                version = cursor.fetchone()[0]
                print(f"SQLite version {version}")
                return True
        except Exception as e:
            print(f"Database connection error: {e}")
            return False

if __name__ == "__main__":
    print("=" * 50)
    print("SQLite Database Manager for SQL Injection Lab")
    print("=" * 50)
    
    db_manager = AdvancedDatabaseManager()
    
    if db_manager.test_connection():
        print("\nDatabase setup completed successfully!")
        print(f"Database file: {db_manager.db_path}")
        
        # Show record counts
        with db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM users")
            user_count = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM products")
            product_count = cursor.fetchone()[0]
            
            print(f"Users: {user_count}")
            print(f"Products: {product_count}")
    else:
        print("\nDatabase setup failed")