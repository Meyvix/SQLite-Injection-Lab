"""
Web Application Firewall (WAF) Middleware
Protects against SQL injection and other attacks
"""

from flask import request, abort, g
import re
import time
import hashlib
from functools import wraps
from collections import defaultdict
import json

class WebApplicationFirewall:
    """Simple Web Application Firewall"""
    
    def __init__(self):
        self.rules = self.load_rules()
        self.ip_blacklist = set()
        self.ip_rates = defaultdict(list)
        self.setup_rules()
    
    def load_rules(self):
        """Load WAF rules"""
        return [
            # SQL Injection rules
            {
                'id': 'SQLi-001',
                'name': 'SQL Injection - Basic',
                'pattern': r"(?i)(\b(union|select|insert|update|delete|drop|alter|create|truncate)\b.*\b(from|where|into|values|set)\b)",
                'action': 'block',
                'score': 10
            },
            {
                'id': 'SQLi-002',
                'name': 'SQL Injection - Tautology',
                'pattern': r"['\"]\s*(or|and)\s*['\"]?\s*[=<>]?\s*['\"]?\s*\w*\s*['\"]?\s*=\s*['\"]?\s*\w*",
                'action': 'block',
                'score': 15
            },
            {
                'id': 'SQLi-003',
                'name': 'SQL Injection - Comment',
                'pattern': r"(--|#|/\*|\*/)",
                'action': 'block',
                'score': 8
            },
            # XSS rules
            {
                'id': 'XSS-001',
                'name': 'XSS - Script Tags',
                'pattern': r"(<script.*?>.*?</script>|<script.*?/>)",
                'action': 'block',
                'score': 20
            },
            {
                'id': 'XSS-002',
                'name': 'XSS - Event Handlers',
                'pattern': r"(onload|onerror|onclick|onmouseover)\s*=",
                'action': 'block',
                'score': 15
            },
            # Path Traversal
            {
                'id': 'PT-001',
                'name': 'Path Traversal',
                'pattern': r"(\.\./|\.\.\\|~/|/etc/|/bin/|/tmp/)",
                'action': 'block',
                'score': 12
            },
            # Command Injection
            {
                'id': 'CI-001',
                'name': 'Command Injection',
                'pattern': r"(;|\||&|\$\(|\`|\||<|>)",
                'action': 'block',
                'score': 18
            }
        ]
    
    def setup_rules(self):
        """Compile regex rules"""
        for rule in self.rules:
            rule['compiled'] = re.compile(rule['pattern'], re.IGNORECASE)
    
    def inspect_request(self, request):
        """Inspect incoming request"""
        threats = []
        total_score = 0
        
        # Check GET parameters
        for key, values in request.args.lists():
            for value in values:
                threats.extend(self.check_value(value, 'GET', key))
        
        # Check POST parameters
        if request.form:
            for key, values in request.form.lists():
                for value in values:
                    threats.extend(self.check_value(value, 'POST', key))
        
        # Check JSON data
        if request.is_json:
            data = request.get_json()
            threats.extend(self.check_json(data, 'JSON'))
        
        # Check headers
        for header, value in request.headers.items():
            threats.extend(self.check_value(value, 'HEADER', header))
        
        # Calculate total score
        for threat in threats:
            total_score += threat['score']
        
        return {
            'threats': threats,
            'total_score': total_score,
            'block': total_score >= 25  # Blocking threshold
        }
    
    def check_value(self, value, source_type, key):
        """Check a single value"""
        threats = []
        
        if not isinstance(value, str):
            value = str(value)
        
        for rule in self.rules:
            if rule['compiled'].search(value):
                threat = {
                    'rule_id': rule['id'],
                    'rule_name': rule['name'],
                    'value': value[:100],
                    'source': source_type,
                    'key': key,
                    'score': rule['score'],
                    'action': rule['action']
                }
                threats.append(threat)
        
        return threats
    
    def check_json(self, data, source_type):
        """Check JSON data"""
        threats = []
        
        def recursive_check(obj, path=""):
            if isinstance(obj, dict):
                for k, v in obj.items():
                    recursive_check(v, f"{path}.{k}")
            elif isinstance(obj, list):
                for i, item in enumerate(obj):
                    recursive_check(item, f"{path}[{i}]")
            elif isinstance(obj, (str, int, float)):
                threats.extend(self.check_value(str(obj), source_type, path))
        
        recursive_check(data)
        return threats
    
    def rate_limit(self, ip_address, max_requests=100, window_seconds=60):
        """Rate limiting"""
        now = time.time()
        
        # Remove old requests
        self.ip_rates[ip_address] = [
            req_time for req_time in self.ip_rates[ip_address]
            if now - req_time < window_seconds
        ]
        
        # Check request count
        if len(self.ip_rates[ip_address]) >= max_requests:
            return False
        
        # Add new request
        self.ip_rates[ip_address].append(now)
        return True
    
    def middleware(self, f):
        """Flask middleware decorator"""
        @wraps(f)
        def decorated_function(*args, **kwargs):
            client_ip = request.remote_addr
            
            # Check blacklist
            if client_ip in self.ip_blacklist:
                abort(403, description="IP blocked by WAF")
            
            # Check rate limiting
            if not self.rate_limit(client_ip):
                abort(429, description="Too many requests")
            
            # Inspect request
            inspection_result = self.inspect_request(request)
            
            if inspection_result['block']:
                # Add to blacklist
                self.ip_blacklist.add(client_ip)
                
                # Log attack
                self.log_attack(client_ip, inspection_result)
                
                abort(403, description="Request blocked by WAF")
            
            # Add result to context
            g.waf_result = inspection_result
            
            return f(*args, **kwargs)
        return decorated_function
    
    def log_attack(self, ip_address, inspection_result):
        """Log attack attempt"""
        log_entry = {
            'timestamp': time.strftime("%Y-%m-%d %H:%M:%S"),
            'ip': ip_address,
            'score': inspection_result['total_score'],
            'threats': inspection_result['threats'],
            'path': request.path,
            'method': request.method
        }
        
        # Save to file
        from pathlib import Path
        base_dir = Path(__file__).parent.parent
        log_dir = base_dir / 'logs'
        log_dir.mkdir(exist_ok=True)
        
        with open(log_dir / 'waf_attacks.log', 'a') as f:
            f.write(json.dumps(log_entry) + '\n')
        
        print(f"WAF blocked attack from {ip_address} with score {inspection_result['total_score']}")

# Create WAF instance
waf = WebApplicationFirewall()

# Example usage in Flask app
"""
from flask import Flask
from waf_middleware import waf

app = Flask(__name__)

@app.before_request
def apply_waf():
    return waf.middleware(lambda: None)()

@app.route('/')
def index():
    return "Hello World"
"""