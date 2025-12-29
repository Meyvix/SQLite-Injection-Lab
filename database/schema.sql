
---

## 9. `database/schema.sql`

```sql
-- SQL Injection Lab - Database Schema
-- For educational purposes only

-- Enable foreign keys
PRAGMA foreign_keys = ON;

-- Users table with security features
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
    must_change_password BOOLEAN DEFAULT 0,
    
    -- Indexes for performance
    INDEX idx_users_username (username),
    INDEX idx_users_email (email),
    INDEX idx_users_role (role)
);

-- Audit log table
CREATE TABLE IF NOT EXISTS audit_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    action_type VARCHAR(50),
    description TEXT,
    ip_address VARCHAR(45),
    user_agent TEXT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL,
    
    INDEX idx_audit_user_id (user_id),
    INDEX idx_audit_timestamp (timestamp),
    INDEX idx_audit_action (action_type)
);

-- Products table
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
    
    FOREIGN KEY (created_by) REFERENCES users(id) ON DELETE SET NULL,
    
    INDEX idx_products_name (name),
    INDEX idx_products_category (category),
    INDEX idx_products_price (price),
    INDEX idx_products_active (is_active)
);

-- Orders table
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    total_price DECIMAL(10, 2),
    status VARCHAR(20) DEFAULT 'pending',
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    notes TEXT,
    
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE,
    
    INDEX idx_orders_user_id (user_id),
    INDEX idx_orders_product_id (product_id),
    INDEX idx_orders_status (status),
    INDEX idx_orders_date (order_date)
);

-- SQL query log table
CREATE TABLE IF NOT EXISTS sql_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    query TEXT NOT NULL,
    parameters TEXT,
    user_id INTEGER,
    ip_address VARCHAR(45),
    execution_time REAL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_malicious BOOLEAN DEFAULT 0,
    
    INDEX idx_sql_log_timestamp (timestamp),
    INDEX idx_sql_log_user (user_id),
    INDEX idx_sql_log_ip (ip_address),
    INDEX idx_sql_log_malicious (is_malicious)
);

-- Suspicious IPs table
CREATE TABLE IF NOT EXISTS suspicious_ips (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ip_address VARCHAR(45) UNIQUE NOT NULL,
    attempt_count INTEGER DEFAULT 1,
    last_attempt TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_blocked BOOLEAN DEFAULT 0,
    block_reason TEXT,
    
    INDEX idx_suspicious_ips_address (ip_address),
    INDEX idx_suspicious_ips_blocked (is_blocked),
    INDEX idx_suspicious_ips_last_attempt (last_attempt)
);

-- Security events table
CREATE TABLE IF NOT EXISTS security_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_type VARCHAR(50),
    threat_level INTEGER,
    details TEXT,
    source_ip VARCHAR(45),
    user_id INTEGER,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    INDEX idx_security_events_type (event_type),
    INDEX idx_security_events_level (threat_level),
    INDEX idx_security_events_ip (source_ip),
    INDEX idx_security_events_timestamp (timestamp)
);

-- Comments table (for testing second-order injection)
CREATE TABLE IF NOT EXISTS comments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    product_id INTEGER,
    comment TEXT,
    rating INTEGER CHECK (rating >= 1 AND rating <= 5),
    is_approved BOOLEAN DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE,
    
    INDEX idx_comments_user (user_id),
    INDEX idx_comments_product (product_id),
    INDEX idx_comments_approved (is_approved)
);

-- API keys table (for testing)
CREATE TABLE IF NOT EXISTS api_keys (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    api_key VARCHAR(64) UNIQUE NOT NULL,
    name VARCHAR(50),
    permissions TEXT,
    last_used TIMESTAMP,
    is_active BOOLEAN DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    
    INDEX idx_api_keys_user (user_id),
    INDEX idx_api_keys_key (api_key),
    INDEX idx_api_keys_active (is_active)
);

-- View for user statistics
CREATE VIEW IF NOT EXISTS user_stats AS
SELECT 
    u.id,
    u.username,
    u.role,
    u.created_at,
    COUNT(DISTINCT o.id) as total_orders,
    COUNT(DISTINCT c.id) as total_comments,
    SUM(o.total_price) as total_spent,
    MAX(o.order_date) as last_order_date
FROM users u
LEFT JOIN orders o ON u.id = o.user_id
LEFT JOIN comments c ON u.id = c.user_id
GROUP BY u.id, u.username, u.role, u.created_at;

-- View for product statistics
CREATE VIEW IF NOT EXISTS product_stats AS
SELECT 
    p.id,
    p.name,
    p.category,
    p.price,
    p.stock,
    COUNT(DISTINCT o.id) as total_orders,
    COUNT(DISTINCT c.id) as total_comments,
    AVG(c.rating) as avg_rating,
    SUM(o.quantity) as total_sold
FROM products p
LEFT JOIN orders o ON p.id = o.product_id
LEFT JOIN comments c ON p.id = c.product_id
WHERE p.is_active = 1
GROUP BY p.id, p.name, p.category, p.price, p.stock;

-- Trigger for updating last_login
CREATE TRIGGER IF NOT EXISTS update_last_login
AFTER UPDATE OF session_token ON users
FOR EACH ROW
WHEN NEW.session_token IS NOT NULL
BEGIN
    UPDATE users SET last_login = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Trigger for logging security events
CREATE TRIGGER IF NOT EXISTS log_security_event
AFTER INSERT ON sql_log
FOR EACH ROW
WHEN NEW.is_malicious = 1
BEGIN
    INSERT INTO security_events (event_type, threat_level, details, source_ip, user_id)
    VALUES ('SQL_INJECTION_ATTEMPT', 8, 
           json_object('query', NEW.query, 'execution_time', NEW.execution_time),
           NEW.ip_address, NEW.user_id);
END;

-- Sample data insertion (for testing)
INSERT OR IGNORE INTO users (username, email, password_hash, salt, role) VALUES
('admin', 'admin@example.com', '8c6976e5b5410415bde908bd4dee15dfb167a9c873fc4bb8a81f6f2ab448a918', 'salt123', 'admin'),
('user1', 'user1@example.com', '2ac9cb7dc02b3c0083eb70898e549b63', 'salt456', 'user'),
('test', 'test@example.com', 'ecd71870d1963316a97e3ac3408c9835ad8cf0f3c1bc703527c30265534f75ae', 'salt789', 'user'),
('alice', 'alice@example.com', '5baa61e4c9b93f3f0682250b6cf8331b7ee68fd8', 'salt101', 'moderator'),
('bob', 'bob@example.com', '5baa61e4c9b93f3f0682250b6cf8331b7ee68fd8', 'salt112', 'user');

INSERT OR IGNORE INTO products (name, description, price, stock, category) VALUES
('Dell XPS Laptop', 'Powerful laptop for developers with 16GB RAM and 1TB SSD', 2500.00, 15, 'Electronics'),
('Clean Code Book', 'Programming best practices book by Robert C. Martin', 45.99, 100, 'Books'),
('Sony Headphones', 'High-quality noise-canceling headphones with 30-hour battery', 299.99, 30, 'Electronics'),
('Python Course', 'Complete Python programming course with exercises', 199.99, 50, 'Education'),
('Logitech Mouse', 'Professional gaming mouse with customizable buttons', 89.99, 75, 'Electronics'),
('Web Security Guide', 'Comprehensive guide to web application security', 79.99, 25, 'Books'),
('SQLite Handbook', 'Complete SQLite database programming guide', 49.99, 40, 'Books');

INSERT OR IGNORE INTO orders (user_id, product_id, quantity, total_price, status) VALUES
(2, 1, 1, 2500.00, 'completed'),
(2, 3, 2, 599.98, 'pending'),
(3, 2, 5, 229.95, 'completed'),
(4, 4, 1, 199.99, 'shipped'),
(5, 5, 3, 269.97, 'pending');

INSERT OR IGNORE INTO comments (user_id, product_id, comment, rating, is_approved) VALUES
(2, 1, 'Excellent laptop for development work!', 5, 1),
(3, 2, 'Very helpful book for improving code quality', 4, 1),
(4, 3, 'Great sound quality and noise cancellation', 5, 1),
(5, 4, 'Comprehensive course for Python beginners', 4, 0),
(2, 5, 'Comfortable mouse for long coding sessions', 4, 1);

-- Create indexes for performance
CREATE INDEX IF NOT EXISTS idx_users_login ON users(username, password_hash);
CREATE INDEX IF NOT EXISTS idx_orders_composite ON orders(user_id, product_id, order_date);
CREATE INDEX IF NOT EXISTS idx_products_search ON products(name, description, category);
CREATE INDEX IF NOT EXISTS idx_comments_search ON comments(product_id, rating, is_approved);

-- Vacuum and analyze for optimal performance
VACUUM;
ANALYZE;

PRAGMA integrity_check;