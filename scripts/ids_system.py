#!/usr/bin/env python3
"""
Intrusion Detection System for SQL Injection
Monitors and detects SQL injection attempts
"""

import sqlite3
import re
import json
import time
from datetime import datetime
import threading
from queue import Queue
import logging
from pathlib import Path

class SQLInjectionDetector:
    def __init__(self, db_path=None):
        if db_path is None:
            base_dir = Path(__file__).parent.parent
            self.db_path = str(base_dir / 'database' / 'app.db')
        else:
            self.db_path = db_path
        
        self.patterns = self.load_patterns()
        self.alert_queue = Queue()
        self.setup_logging()
        
    def load_patterns(self):
        """Load SQL injection detection patterns"""
        patterns = [
            # SQL keywords
            (r"(\b(SELECT|INSERT|UPDATE|DELETE|DROP|UNION|ALTER|CREATE|TRUNCATE)\b.*\b(WHERE|FROM|INTO|VALUES|SET)\b)", "SQL_KEYWORDS"),
            (r"(['\"]\s*(OR|AND)\s*['\"]?\s*[=<>]?\s*['\"]?\s*\w+)", "BOOLEAN_INJECTION"),
            (r"(--|#|/\*|\*/)", "SQL_COMMENT"),
            (r"(\b(SLEEP|WAITFOR|BENCHMARK|PG_SLEEP)\([^)]+\))", "TIME_DELAY"),
            (r"(\b(UNION\s+SELECT|UNION\s+ALL\s+SELECT)\b)", "UNION_INJECTION"),
            (r"(\b(EXEC|EXECUTE|EXEC sp_|xp_)\b)", "COMMAND_EXECUTION"),
            (r"(\b(LOAD_FILE|INTO\s+OUTFILE|INTO\s+DUMPFILE)\b)", "FILE_OPERATION"),
            (r"(\b(CONCAT|GROUP_CONCAT)\s*\([^)]+\))", "CONCATENATION"),
            (r"(\b(SUBSTRING|SUBSTR|MID|LEFT|RIGHT)\s*\([^)]+\))", "STRING_EXTRACTION"),
            (r"(\b(CAST|CONVERT)\s*\([^)]+\))", "TYPE_CONVERSION"),
            (r"(;\s*(SELECT|INSERT|DROP))", "QUERY_CHAINING"),
            (r"(\b(CASE|WHEN|THEN|ELSE|END)\b.*\b(THEN|ELSE)\b)", "CONDITIONAL_LOGIC"),
            (r"(\b(IF|ELSEIF|END IF)\b)", "CONDITIONAL_STATEMENT"),
            (r"(\b(ASCII|CHAR|ORD|BIN|HEX)\s*\([^)]+\))", "CHARACTER_FUNCTIONS"),
            (r"(0x[0-9A-Fa-f]+)", "HEX_ENCODING"),
            (r"(%[0-9A-Fa-f]{2})", "URL_ENCODING"),
            (r"(\.\./|\.\.\\|~/|/etc/|/bin/|/tmp/)", "PATH_TRAVERSAL"),
            (r"(\b(OR)\s+['\"]?['\"]\s*=\s*['\"]?['\"])", "ALWAYS_TRUE"),
            (r"(<\s*script\s*>)", "XSS_ATTEMPT"),
            (r"(\b(alert|document\.cookie|eval)\b)", "XSS_PAYLOAD"),
        ]
        
        return [(re.compile(pattern, re.IGNORECASE), category) for pattern, category in patterns]
    
    def setup_logging(self):
        """Setup logging system"""
        base_dir = Path(__file__).parent.parent
        log_dir = base_dir / 'logs'
        log_dir.mkdir(exist_ok=True)
        
        self.logger = logging.getLogger('SQLi_Detector')
        self.logger.setLevel(logging.DEBUG)
        
        # File handler
        fh = logging.FileHandler(log_dir / 'ids.log', encoding='utf-8')
        fh.setLevel(logging.DEBUG)
        
        # Console handler
        ch = logging.StreamHandler()
        ch.setLevel(logging.INFO)
        
        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        fh.setFormatter(formatter)
        ch.setFormatter(formatter)
        
        self.logger.addHandler(fh)
        self.logger.addHandler(ch)
    
    def analyze_input(self, input_string, source_ip="", user_id=None):
        """Analyze input for SQL injection attempts"""
        threats = []
        
        for pattern, category in self.patterns:
            matches = pattern.findall(input_string)
            if matches:
                threat_level = self.calculate_threat_level(category, len(matches))
                threat = {
                    'timestamp': datetime.now().isoformat(),
                    'input': input_string[:100] + ("..." if len(input_string) > 100 else ""),
                    'category': category,
                    'threat_level': threat_level,
                    'matches': len(matches),
                    'source_ip': source_ip,
                    'user_id': user_id,
                    'pattern': pattern.pattern[:50]
                }
                threats.append(threat)
                
                # Log to database
                self.log_threat(threat)
                
                # Send alert for high threats
                if threat_level >= 7:
                    self.send_alert(threat)
        
        return threats
    
    def calculate_threat_level(self, category, match_count):
        """Calculate threat level"""
        threat_matrix = {
            'SQL_KEYWORDS': 3,
            'BOOLEAN_INJECTION': 7,
            'UNION_INJECTION': 8,
            'TIME_DELAY': 9,
            'COMMAND_EXECUTION': 10,
            'FILE_OPERATION': 9,
            'XSS_ATTEMPT': 6,
        }
        
        base_level = threat_matrix.get(category, 5)
        return min(base_level + (match_count // 3), 10)
    
    def log_threat(self, threat):
        """Log threat to database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO sql_log 
                (query, parameters, user_id, ip_address, execution_time, is_malicious)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                threat['input'],
                json.dumps(threat),
                threat['user_id'],
                threat['source_ip'],
                0,
                1
            ))
            
            conn.commit()
            conn.close()
            
            self.logger.warning(
                f"Threat detected: {threat['category']} "
                f"from IP: {threat['source_ip']} "
                f"level: {threat['threat_level']}/10"
            )
        except Exception as e:
            self.logger.error(f"Error logging threat: {e}")
    
    def send_alert(self, threat):
        """Send alert for critical threats"""
        alert = {
            'type': 'SQL_INJECTION_ALERT',
            'severity': 'HIGH' if threat['threat_level'] >= 8 else 'MEDIUM',
            'message': f"SQL Injection attack detected: {threat['category']}",
            'data': threat,
            'timestamp': datetime.now().isoformat()
        }
        
        self.alert_queue.put(alert)
        self.logger.critical(f"ALERT: SQL Injection attack detected! Level: {threat['threat_level']}")
    
    def monitor_logs(self):
        """Monitor database logs for threats"""
        self.logger.info("Starting database log monitoring...")
        
        last_id = 0
        
        while True:
            try:
                conn = sqlite3.connect(self.db_path)
                cursor = conn.cursor()
                
                cursor.execute('''
                    SELECT id, query, parameters, ip_address, user_id 
                    FROM sql_log 
                    WHERE id > ? AND is_malicious = 0
                    ORDER BY id DESC LIMIT 10
                ''', (last_id,))
                
                rows = cursor.fetchall()
                
                for row in rows:
                    last_id = max(last_id, row['id'])
                    
                    # Analyze query
                    self.analyze_input(
                        row['query'],
                        row['ip_address'],
                        row['user_id']
                    )
                
                conn.close()
                
            except Exception as e:
                self.logger.error(f"Monitoring error: {e}")
            
            time.sleep(5)  # Check every 5 seconds

class RealTimeProtection:
    """Real-time protection middleware"""
    
    def __init__(self, detector):
        self.detector = detector
        self.blocked_ips = set()
        self.suspicious_users = {}
    
    def middleware_protection(self, request):
        """Middleware for request protection"""
        threats = []
        
        # Check GET parameters
        for key, value in request.args.items():
            threats.extend(self.detector.analyze_input(str(value), request.remote_addr))
        
        # Check POST parameters
        if request.form:
            for key, value in request.form.items():
                threats.extend(self.detector.analyze_input(str(value), request.remote_addr))
        
        # Check JSON data
        if request.is_json:
            data = request.get_json()
            threats.extend(self.analyze_json(data, request.remote_addr))
        
        # Apply protection measures
        if threats:
            self.apply_protection_measures(threats, request.remote_addr)
        
        return len(threats) == 0
    
    def analyze_json(self, data, source_ip):
        """Analyze JSON data"""
        threats = []
        
        def recursive_search(obj):
            if isinstance(obj, dict):
                for key, value in obj.items():
                    if isinstance(value, (str, int, float)):
                        threats.extend(self.detector.analyze_input(str(value), source_ip))
                    elif isinstance(value, (dict, list)):
                        recursive_search(value)
            elif isinstance(obj, list):
                for item in obj:
                    recursive_search(item)
        
        recursive_search(data)
        return threats
    
    def apply_protection_measures(self, threats, ip_address):
        """Apply protection measures based on threat level"""
        max_threat_level = max(th.get('threat_level', 0) for th in threats)
        
        if max_threat_level >= 9:
            # Block IP
            self.block_ip(ip_address, "High-level SQL Injection attack")
        
        elif max_threat_level >= 7:
            # Slow down responses
            time.sleep(2)
        
        # Log all threats
        for threat in threats:
            self.detector.logger.warning(
                f"Protection action for IP {ip_address}: "
                f"{threat['category']} (level: {threat['threat_level']})"
            )
    
    def block_ip(self, ip_address, reason):
        """Block IP address"""
        if ip_address not in self.blocked_ips:
            self.blocked_ips.add(ip_address)
            
            # Record in database
            try:
                conn = sqlite3.connect(self.detector.db_path)
                cursor = conn.cursor()
                
                cursor.execute('''
                    INSERT OR REPLACE INTO suspicious_ips 
                    (ip_address, attempt_count, is_blocked, block_reason)
                    VALUES (?, COALESCE((SELECT attempt_count+1 FROM suspicious_ips 
                    WHERE ip_address=?), 1), 1, ?)
                ''', (ip_address, ip_address, reason))
                
                conn.commit()
                conn.close()
                
                self.detector.logger.critical(f"BLOCKED IP {ip_address}. Reason: {reason}")
            except Exception as e:
                self.detector.logger.error(f"Error blocking IP: {e}")

def run_ids():
    """Run the IDS system"""
    detector = SQLInjectionDetector()
    protector = RealTimeProtection(detector)
    
    # Start monitoring in separate thread
    monitor_thread = threading.Thread(target=detector.monitor_logs, daemon=True)
    monitor_thread.start()
    
    print("IDS system started")
    
    # Keep the program running
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nIDS system stopped")

if __name__ == "__main__":
    run_ids()