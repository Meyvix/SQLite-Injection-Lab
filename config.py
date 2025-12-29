"""
Configuration file for SQL Injection Lab
"""

import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent

# Database configuration
DATABASE_PATH = str(BASE_DIR / 'database' / 'app.db')
DATABASE_SCHEMA = str(BASE_DIR / 'database' / 'schema.sql')

# Application configuration
APP_SECRET_KEY = 'supersecretkeychangemeinproduction'
APP_DEBUG = True
APP_HOST = 'localhost'
APP_PORT = 5000

# Logging configuration
LOG_DIR = BASE_DIR / 'logs'
LOG_LEVEL = 'DEBUG'

# Security configuration
MAX_LOGIN_ATTEMPTS = 5
SESSION_TIMEOUT = 3600  # 1 hour
RATE_LIMIT_REQUESTS = 100
RATE_LIMIT_WINDOW = 60  # seconds

# WAF configuration
WAF_ENABLED = True
WAF_BLOCK_THRESHOLD = 25
WAF_BLOCK_DURATION = 3600  # 1 hour

# Testing configuration
TEST_USERS = [
    {'username': 'admin', 'password': 'Admin123', 'role': 'admin'},
    {'username': 'user1', 'password': 'User123', 'role': 'user'},
    {'username': 'test', 'password': 'Test123', 'role': 'user'},
]

TEST_PRODUCTS = [
    {'name': 'Dell XPS Laptop', 'description': 'Powerful laptop for developers', 'price': 2500.00, 'stock': 15},
    {'name': 'Clean Code Book', 'description': 'Programming best practices book', 'price': 45.99, 'stock': 100},
    {'name': 'Sony Headphones', 'description': 'High-quality noise-canceling headphones', 'price': 299.99, 'stock': 30},
]

# Payload files
PAYLOADS_DIR = BASE_DIR / 'payloads'
SQLITE_PAYLOADS_FILE = str(PAYLOADS_DIR / 'sqlite_payloads.txt')
WAF_BYPASS_FILE = str(PAYLOADS_DIR / 'bypass_waf.txt')
ADVANCED_INJECTION_FILE = str(PAYLOADS_DIR / 'advanced_injection.txt')

# Reports directory
REPORTS_DIR = BASE_DIR / 'reports'

# Ensure directories exist
def setup_directories():
    """Create necessary directories"""
    directories = [
        BASE_DIR / 'database',
        BASE_DIR / 'logs',
        BASE_DIR / 'reports',
        BASE_DIR / 'payloads',
        BASE_DIR / 'app' / 'templates',
        BASE_DIR / 'app' / 'static',
    ]
    
    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)
        print(f"Created directory: {directory}")

if __name__ == "__main__":
    setup_directories()
    print("Configuration loaded successfully")