from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
import sqlite3
import logging
import time
import json
from datetime import datetime
import hashlib
import re
from pathlib import Path
import sys

# Add project root to sys.path
base_dir = Path(__file__).parent.parent
sys.path.append(str(base_dir))

app = Flask(__name__, 
            template_folder=str(base_dir / 'app' / 'templates'),
            static_folder=str(base_dir / 'app' / 'static'))
app.secret_key = 'supersecretkeychangemeinproduction'

# Database path for Windows
db_path = str(base_dir / 'database' / 'app.db')
app.config['DATABASE'] = db_path
print(f"Database path: {db_path}")

# Create required directories
log_dir = base_dir / 'logs'
log_dir.mkdir(exist_ok=True)

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_dir / 'app.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# Database connection function
def get_db_connection():
    conn = sqlite3.connect(app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    return conn

# Simple hash function for testing
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# === Vulnerable Pages ===

@app.route('/')
def index():
    return render_template('index.html')

# 1. Classic SQL Injection in login
@app.route('/vulnerable_login', methods=['GET', 'POST'])
def vulnerable_login():
    """Login page with classic SQL Injection vulnerability"""
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        
        # Vulnerable query - direct string concatenation
        query = f"SELECT * FROM users WHERE username = '{username}' AND password_hash = '{hash_password(password)}'"
        
        logger.warning(f"Vulnerable query executed: {query}")
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(query)
            user = cursor.fetchone()
            
            if user:
                session['user_id'] = user['id']
                session['username'] = user['username']
                logger.info(f"User logged in: {username}")
                flash('Login successful!', 'success')
                return redirect(url_for('dashboard'))
            else:
                flash('Invalid username or password', 'danger')
                logger.warning(f"Failed login attempt for user: {username}")
        except Exception as e:
            logger.error(f"Query error: {e}")
            flash(f'System error: {str(e)[:50]}', 'danger')
        finally:
            conn.close()
    
    return render_template('vulnerable_login.html')

# 2. Vulnerable search with Union-Based Injection
@app.route('/vulnerable_search', methods=['GET'])
def vulnerable_search():
    """Search page with Union-Based SQL Injection vulnerability"""
    search_term = request.args.get('q', '')
    results = []
    
    if search_term:
        # Vulnerable query for Union Attack
        query = f"""
        SELECT id, name, description, price 
        FROM products 
        WHERE name LIKE '%{search_term}%' 
        OR description LIKE '%{search_term}%'
        """
        
        logger.warning(f"Vulnerable search query: {query}")
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(query)
            results = cursor.fetchall()
        except Exception as e:
            logger.error(f"Search error: {e}")
            flash(f'Search error: {str(e)[:50]}', 'danger')
        finally:
            conn.close()
    
    return render_template('vulnerable_search.html', results=results, search_term=search_term)

# 3. Vulnerable order placement with Blind SQL Injection
@app.route('/vulnerable_order', methods=['POST'])
def vulnerable_order():
    """Order placement with Blind SQL Injection vulnerability"""
    if 'user_id' not in session:
        return redirect(url_for('vulnerable_login'))
    
    product_id = request.form.get('product_id')
    quantity = request.form.get('quantity', 1)
    
    # Blind SQL Injection vulnerable
    query = f"""
    INSERT INTO orders (user_id, product_id, quantity, total_price)
    VALUES (
        {session['user_id']},
        {product_id},
        {quantity},
        (SELECT price FROM products WHERE id = {product_id}) * {quantity}
    )
    """
    
    logger.warning(f"Vulnerable order query: {query}")
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute(query)
        conn.commit()
        flash('Order placed successfully', 'success')
    except Exception as e:
        logger.error(f"Order error: {e}")
        flash(f'Order error: {str(e)[:50]}', 'danger')
    finally:
        conn.close()
    
    return redirect(url_for('products'))

# 4. Vulnerable reporting with Time-Based Blind Injection
@app.route('/vulnerable_report', methods=['GET'])
def vulnerable_report():
    """Reporting with Time-Based Blind SQL Injection vulnerability"""
    date_from = request.args.get('from', '2024-01-01')
    date_to = request.args.get('to', '2024-12-31')
    
    if 'user_id' not in session:
        return redirect(url_for('vulnerable_login'))
    
    # Time-Based Blind SQL Injection vulnerable
    query = f"""
    SELECT * FROM orders 
    WHERE order_date BETWEEN '{date_from}' AND '{date_to}'
    AND user_id = {session.get('user_id', 0)}
    """
    
    logger.warning(f"Vulnerable report query: {query}")
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        start_time = time.time()
        cursor.execute(query)
        results = cursor.fetchall()
        exec_time = time.time() - start_time
        logger.info(f"Query execution time: {exec_time:.4f} seconds")
    except Exception as e:
        logger.error(f"Report error: {e}")
        results = []
        flash(f'Report error: {str(e)[:50]}', 'danger')
    finally:
        conn.close()
    
    return render_template('vulnerable_report.html', results=results)

# 5. Vulnerable user profile with Second-Order Injection
@app.route('/vulnerable_profile/<user_id>')
def vulnerable_profile(user_id):
    """User profile with Second-Order SQL Injection vulnerability"""
    # Second-Order SQL Injection vulnerable
    query = f"SELECT * FROM users WHERE id = {user_id}"
    
    logger.warning(f"Vulnerable profile query: {query}")
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute(query)
        user = cursor.fetchone()
    except Exception as e:
        logger.error(f"Profile error: {e}")
        user = None
        flash(f'Profile error: {str(e)[:50]}', 'danger')
    finally:
        conn.close()
    
    if not user:
        return '<div class="alert alert-danger">User not found</div>'
    
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>User Profile</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    </head>
    <body>
        <div class="container mt-4">
            <h2 class="text-danger">Vulnerable User Profile</h2>
            <div class="card">
                <div class="card-body">
                    <h5 class="card-title">{user['username']}</h5>
                    <p class="card-text"><strong>Email:</strong> {user['email']}</p>
                    <p class="card-text"><strong>Role:</strong> {user['role']}</p>
                    <p class="card-text"><strong>Created:</strong> {user['created_at']}</p>
                </div>
            </div>
        </div>
    </body>
    </html>
    '''

# === Secure Pages ===

@app.route('/secure_login', methods=['GET', 'POST'])
def secure_login():
    """Secure login page with Parameterized Queries"""
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        
        # Secure query with parameter
        query = "SELECT * FROM users WHERE username = ?"
        
        logger.info(f"Secure query for user: {username}")
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(query, (username,))
            user = cursor.fetchone()
            
            if user and user['password_hash'] == hash_password(password):
                session['user_id'] = user['id']
                session['username'] = user['username']
                logger.info(f"User securely logged in: {username}")
                flash('Login successful! (Secure method)', 'success')
                return redirect(url_for('dashboard'))
            else:
                flash('Invalid username or password', 'danger')
        except Exception as e:
            logger.error(f"Secure query error: {e}")
            flash('System error', 'danger')
        finally:
            conn.close()
    
    return render_template('secure_login.html')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('vulnerable_login'))
    
    return render_template('dashboard.html', username=session.get('username', 'User'))

@app.route('/products')
def products():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products WHERE is_active = 1")
    products = cursor.fetchall()
    conn.close()
    
    html = '''
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Products</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    </head>
    <body>
        <div class="container mt-4">
            <h2>Products</h2>
            <div class="row">
    '''
    
    for product in products:
        html += f'''
        <div class="col-md-4 mb-3">
            <div class="card h-100">
                <div class="card-body">
                    <h5 class="card-title">{product['name']}</h5>
                    <p class="card-text">{product['description'][:100] if product['description'] else ''}</p>
                    <p class="text-success"><strong>${product['price']}</strong></p>
                    <p class="text-muted">Stock: {product['stock']}</p>
                    <form method="POST" action="/vulnerable_order">
                        <input type="hidden" name="product_id" value="{product['id']}">
                        <div class="input-group">
                            <input type="number" name="quantity" value="1" min="1" max="{product['stock']}" class="form-control">
                            <button type="submit" class="btn btn-danger">Order</button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
        '''
    
    html += '''
            </div>
            <a href="/" class="btn btn-secondary mt-3">Back</a>
        </div>
    </body>
    </html>
    '''
    
    return html

if __name__ == '__main__':
    print("=" * 60)
    print("SQL Injection Lab - Vulnerable Application")
    print("=" * 60)
    print(f"URL: http://localhost:5000")
    print(f"Database: {db_path}")
    print("=" * 60)
    app.run(debug=True, port=5000)