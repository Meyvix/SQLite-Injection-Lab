import sqlite3
import re
import hashlib
import time
from typing import Any, Optional, List, Tuple, Dict
from dataclasses import dataclass
from enum import Enum
import logging

class ThreatLevel(Enum):
    SAFE = 1
    LOW = 2
    MEDIUM = 3
    HIGH = 4
    CRITICAL = 5

@dataclass
class SecurityEvent:
    timestamp: str
    event_type: str
    threat_level: ThreatLevel
    details: Dict[str, Any]
    source_ip: str
    user_id: Optional[int]

class SecureSQLiteConnection:
    """Secure SQLite connection with defense capabilities"""
    
    def __init__(self, db_path: str, max_connections: int = 10):
        self.db_path = db_path
        self.connection_pool = []
        self.max_connections = max_connections
        self.security_events = []
        self.setup_logging()
        
        # Allowed keywords whitelist
        self.allowed_keywords = {
            'SELECT', 'INSERT', 'UPDATE', 'DELETE', 'FROM', 'WHERE',
            'JOIN', 'LEFT', 'RIGHT', 'INNER', 'OUTER', 'ON', 'AND',
            'OR', 'NOT', 'IN', 'BETWEEN', 'LIKE', 'IS', 'NULL',
            'ORDER BY', 'GROUP BY', 'HAVING', 'LIMIT', 'OFFSET',
            'VALUES', 'SET', 'AS', 'COUNT', 'SUM', 'AVG', 'MIN', 'MAX'
        }
        
        # Blocked patterns blacklist
        self.blocked_patterns = [
            (r"(?i)\b(DROP|TRUNCATE|ALTER|CREATE|EXEC|EXECUTE|SHUTDOWN|--|#|/\*|\*/)\b", "DANGEROUS_KEYWORD"),
            (r"(?i)\b(UNION\s+SELECT|UNION\s+ALL\s+SELECT)\b", "UNION_INJECTION"),
            (r"(?i)\b(SLEEP|WAITFOR|BENCHMARK|PG_SLEEP)\s*\(.*\)", "TIME_BASED_INJECTION"),
            (r"(?i)\b(LOAD_FILE|INTO\s+(OUTFILE|DUMPFILE))\b", "FILE_OPERATION"),
            (r"['\"]\s*(OR|AND)\s*['\"]?\s*[=<>]?\s*['\"]?\s*\w*\s*['\"]?\s*=\s*['\"]?\s*\w*", "BOOLEAN_INJECTION"),
            (r";\s*\w+", "QUERY_CHAINING"),
            (r"0x[0-9A-Fa-f]+", "HEX_ENCODING"),
            (r"%[0-9A-Fa-f]{2}", "URL_ENCODING"),
        ]
        
        self.compiled_patterns = [(re.compile(pattern), desc) for pattern, desc in self.blocked_patterns]
    
    def setup_logging(self):
        """Setup logging system"""
        self.logger = logging.getLogger('SecureSQLite')
        self.logger.setLevel(logging.INFO)
        
        from pathlib import Path
        base_dir = Path(__file__).parent.parent
        log_dir = base_dir / 'logs'
        log_dir.mkdir(exist_ok=True)
        
        handler = logging.FileHandler(log_dir / 'secure_db.log', encoding='utf-8')
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)
    
    def get_connection(self):
        """Get connection from pool"""
        if len(self.connection_pool) < self.max_connections:
            conn = sqlite3.connect(self.db_path)
            conn.execute("PRAGMA foreign_keys = ON")
            conn.row_factory = sqlite3.Row
            self.connection_pool.append(conn)
            return conn
        else:
            raise Exception("Connection pool exhausted")
    
    def validate_query(self, query: str, params: Optional[Tuple] = None) -> Tuple[bool, List[str]]:
        """Validate query before execution"""
        warnings = []
        
        # 1. Check Keyword Whitelist
        words = re.findall(r'\b[A-Z_]+\b', query.upper())
        for word in words:
            if word not in self.allowed_keywords and len(word) > 2:
                warnings.append(f"Keyword '{word}' not in whitelist")
        
        # 2. Check Blacklist Patterns
        for pattern, description in self.compiled_patterns:
            if pattern.search(query):
                warnings.append(f"Blocked pattern detected: {description}")
        
        # 3. Check parameter count
        if params:
            placeholders = query.count('?')
            if placeholders != len(params):
                warnings.append(f"Parameter count mismatch: {placeholders} placeholders, {len(params)} parameters")
        
        # 4. Check query length
        if len(query) > 10000:
            warnings.append("Query too long (potential DoS)")
        
        # 5. Check for dangerous functions
        dangerous_functions = ['LOAD_EXTENSION', 'ENABLE_LOAD_EXTENSION']
        for func in dangerous_functions:
            if func in query.upper():
                warnings.append(f"Dangerous function detected: {func}")
        
        return len(warnings) == 0, warnings
    
    def execute_secure(self, query: str, params: Optional[Tuple] = None, 
                      user_id: Optional[int] = None, ip: Optional[str] = None) -> Any:
        """Execute query securely"""
        
        # Step 1: Validation
        is_valid, warnings = self.validate_query(query, params)
        
        if not is_valid:
            self.log_security_event(
                ThreatLevel.HIGH,
                "QUERY_VALIDATION_FAILED",
                {"query": query[:200], "params": params, "warnings": warnings},
                ip,
                user_id
            )
            raise ValueError(f"Query validation failed: {warnings}")
        
        # Step 2: Rate limiting
        if not self.check_rate_limit(ip, user_id):
            self.log_security_event(
                ThreatLevel.MEDIUM,
                "RATE_LIMIT_EXCEEDED",
                {"query": query[:100], "ip": ip, "user_id": user_id},
                ip,
                user_id
            )
            raise Exception("Rate limit exceeded")
        
        # Step 3: Execute query with timing
        conn = self.get_connection()
        cursor = conn.cursor()
        
        start_time = time.time()
        try:
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            execution_time = time.time() - start_time
            
            # Step 4: Check execution time
            if execution_time > 5.0:
                self.log_security_event(
                    ThreatLevel.MEDIUM,
                    "LONG_EXECUTION_TIME",
                    {"query": query[:100], "time": execution_time},
                    ip,
                    user_id
                )
            
            # Step 5: Log query
            self.log_query(query, params, user_id, ip, execution_time)
            
            # Return results
            if query.strip().upper().startswith('SELECT'):
                return cursor.fetchall()
            else:
                conn.commit()
                return cursor.rowcount
                
        except sqlite3.Error as e:
            self.log_security_event(
                ThreatLevel.CRITICAL,
                "SQL_ERROR",
                {"query": query[:200], "error": str(e), "params": params},
                ip,
                user_id
            )
            raise
        finally:
            cursor.close()
    
    def prepared_statement(self, query_template: str):
        """Create secure prepared statement"""
        def execute(**kwargs):
            # Convert parameters to tuple
            params = tuple(kwargs.values())
            
            # Replace named parameters with ?
            param_names = list(kwargs.keys())
            safe_query = query_template
            
            for name in param_names:
                safe_query = safe_query.replace(f":{name}", "?")
            
            return self.execute_secure(safe_query, params)
        
        return execute
    
    def check_rate_limit(self, ip: Optional[str], user_id: Optional[int]) -> bool:
        """Check rate limit"""
        # Implement rate limiting logic here
        # Could use Redis or other cache
        return True
    
    def log_query(self, query: str, params: Optional[Tuple], user_id: Optional[int], 
                 ip: Optional[str], execution_time: float):
        """Log query execution"""
        self.logger.info(
            f"Query executed - User: {user_id}, IP: {ip}, "
            f"Time: {execution_time:.3f}s, Query: {query[:100]}..."
        )
    
    def log_security_event(self, level: ThreatLevel, event_type: str, 
                          details: Dict[str, Any], source_ip: str, user_id: Optional[int]):
        """Log security event"""
        event = SecurityEvent(
            timestamp=time.strftime("%Y-%m-%d %H:%M:%S"),
            event_type=event_type,
            threat_level=level,
            details=details,
            source_ip=source_ip,
            user_id=user_id
        )
        
        self.security_events.append(event)
        
        # Log based on threat level
        log_method = {
            ThreatLevel.LOW: self.logger.debug,
            ThreatLevel.MEDIUM: self.logger.warning,
            ThreatLevel.HIGH: self.logger.error,
            ThreatLevel.CRITICAL: self.logger.critical
        }.get(level, self.logger.info)
        
        log_method(f"Security Event: {event_type} - Level: {level.name} - IP: {source_ip}")
        
        # Send alert for high levels
        if level in [ThreatLevel.HIGH, ThreatLevel.CRITICAL]:
            self.send_alert(event)
    
    def send_alert(self, event: SecurityEvent):
        """Send security alert"""
        print(f"ALERT: {event.event_type} from {event.source_ip}")
    
    def get_security_report(self) -> Dict[str, Any]:
        """Get security report"""
        report = {
            'total_events': len(self.security_events),
            'high_threats': len([e for e in self.security_events 
                               if e.threat_level in [ThreatLevel.HIGH, ThreatLevel.CRITICAL]]),
            'recent_events': [e.__dict__ for e in self.security_events[-10:]],
            'blocked_patterns': [desc for _, desc in self.blocked_patterns],
            'allowed_keywords': list(self.allowed_keywords)
        }
        return report

# Example usage
def example_usage():
    # Create secure connection
    from pathlib import Path
    base_dir = Path(__file__).parent.parent
    db_path = str(base_dir / 'database' / 'app.db')
    
    secure_db = SecureSQLiteConnection(db_path)
    
    # 1. Use prepared statement
    get_user = secure_db.prepared_statement(
        "SELECT * FROM users WHERE username = :username AND is_active = 1"
    )
    
    try:
        users = get_user(username="admin")
        print(f"Found {len(users)} users")
    except Exception as e:
        print(f"Error: {e}")
    
    # 2. Direct execution with parameters
    try:
        results = secure_db.execute_secure(
            "SELECT * FROM products WHERE price > ? AND stock > ?",
            (100, 0),
            user_id=1,
            ip="192.168.1.100"
        )
        print(f"Found {len(results)} products")
    except Exception as e:
        print(f"Error: {e}")
    
    # 3. Get security report
    report = secure_db.get_security_report()
    print(f"Security events: {report['total_events']}")
    print(f"High threats: {report['high_threats']}")

if __name__ == "__main__":
    example_usage()