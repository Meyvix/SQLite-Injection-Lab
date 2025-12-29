#!/usr/bin/env python3
"""
SQLMap Integration Script
Interface to SQLMap for advanced testing
"""

import subprocess
import json
import sys
import os
import time
from pathlib import Path

class SQLMapIntegration:
    def __init__(self, sqlmap_path=None):
        """Initialize SQLMap integration"""
        self.sqlmap_path = self.find_sqlmap(sqlmap_path)
    
    def find_sqlmap(self, sqlmap_path):
        """Find SQLMap installation"""
        if sqlmap_path and os.path.exists(sqlmap_path):
            return sqlmap_path
        
        # Try common locations
        possible_paths = [
            '/usr/bin/sqlmap',
            '/usr/local/bin/sqlmap',
            'sqlmap',
            './sqlmap/sqlmap.py',
            'C:\\sqlmap\\sqlmap.py',
            str(Path.home() / 'sqlmap' / 'sqlmap.py')
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                return path
        
        return 'sqlmap'  # Hope it's in PATH
    
    def check_installation(self):
        """Check if SQLMap is installed"""
        try:
            result = subprocess.run(
                [self.sqlmap_path, '--version'],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if 'sqlmap' in result.stdout.lower():
                print(f"[+] SQLMap found: {self.sqlmap_path}")
                version_line = result.stdout.split('\n')[0]
                print(f"[+] Version: {version_line}")
                return True
            else:
                print(f"[-] SQLMap not found at {self.sqlmap_path}")
                return False
                
        except FileNotFoundError:
            print(f"[-] SQLMap not found at {self.sqlmap_path}")
            print("[*] Download SQLMap from: https://github.com/sqlmapproject/sqlmap")
            return False
        except Exception as e:
            print(f"[-] Error checking SQLMap: {e}")
            return False
    
    def run_basic_test(self, target_url):
        """Run basic SQLMap test"""
        print(f"\n[*] Running basic SQLMap test on: {target_url}")
        
        # Create output directory
        output_dir = 'reports/sqlmap_basic'
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        
        command = [
            self.sqlmap_path,
            '-u', target_url,
            '--batch',
            '--level', '3',
            '--risk', '2',
            '--random-agent',
            '--output-dir', output_dir,
            '--flush-session'
        ]
        
        try:
            print("[*] Starting SQLMap (this may take a while)...")
            process = subprocess.Popen(
                command,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                universal_newlines=True
            )
            
            # Show important output
            for line in process.stdout:
                line_lower = line.lower()
                if any(keyword in line_lower for keyword in 
                      ['injection', 'vulnerable', 'payload', 'exploit', 'database']):
                    print(f"    {line.strip()}")
            
            process.wait()
            
            # Check for results
            self.parse_results(output_dir)
            
        except KeyboardInterrupt:
            print("\n[-] Test interrupted")
        except Exception as e:
            print(f"[-] Error: {e}")
    
    def run_advanced_test(self, target_url):
        """Run advanced SQLMap test"""
        print(f"\n[*] Running advanced SQLMap test on: {target_url}")
        
        timestamp = time.strftime('%Y%m%d_%H%M%S')
        output_dir = f'reports/sqlmap_advanced_{timestamp}'
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        
        command = [
            self.sqlmap_path,
            '-u', target_url,
            '--batch',
            '--level', '5',
            '--risk', '3',
            '--random-agent',
            '--technique', 'BEUSTQ',
            '--output-dir', output_dir,
            '--dump',
            '--dump-all',
            '--exclude-sysdbs',
            '--threads', '5'
        ]
        
        try:
            print("[*] Starting advanced SQLMap scan...")
            print("[*] This will take significant time")
            
            with open(f'{output_dir}/sqlmap.log', 'w') as log_file:
                process = subprocess.Popen(
                    command,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True
                )
                
                for line in process.stdout:
                    log_file.write(line)
                    
                    # Show important messages
                    line_lower = line.lower()
                    if any(keyword in line_lower for keyword in 
                          ['injection', 'vulnerable', 'dump', 'database', 'table']):
                        print(f"    {line.strip()}")
            
            process.wait()
            
            print(f"\n[+] Advanced scan complete. Results in: {output_dir}")
            self.generate_summary(output_dir)
            
        except KeyboardInterrupt:
            print("\n[-] Scan interrupted")
        except Exception as e:
            print(f"[-] Error: {e}")
    
    def parse_results(self, output_dir):
        """Parse SQLMap results"""
        target_dir = Path(output_dir) / 'target'
        
        if not target_dir.exists():
            print("[-] No target directory found")
            return
        
        # Check for dump files
        dump_files = list(target_dir.glob('*.csv'))
        
        if dump_files:
            print(f"\n[+] Found {len(dump_files)} dump files:")
            for dump_file in dump_files:
                print(f"    - {dump_file.name}")
                
                # Show sample data
                try:
                    with open(dump_file, 'r', encoding='utf-8', errors='ignore') as f:
                        lines = f.readlines()[:3]
                        if lines:
                            print(f"      Sample: {lines[1].strip()[:100]}...")
                except:
                    pass
        
        # Check log file
        log_file = target_dir / 'log'
        if log_file.exists():
            try:
                with open(log_file, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                    
                    if 'injection' in content.lower():
                        print("\n[+] SQL Injection vulnerabilities found!")
            except Exception as e:
                print(f"[-] Error parsing log: {e}")
    
    def generate_summary(self, output_dir):
        """Generate summary report"""
        summary_file = Path(output_dir) / 'summary.txt'
        
        with open(summary_file, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write("SQLMAP ADVANCED SCAN SUMMARY\n")
            f.write("="*70 + "\n\n")
            
            target_dir = Path(output_dir) / 'target'
            
            if target_dir.exists():
                dump_files = list(target_dir.glob('*.csv'))
                f.write(f"Dump files: {len(dump_files)}\n")
                
                for dump_file in dump_files:
                    f.write(f"\n- {dump_file.name}\n")
                    
                    try:
                        with open(dump_file, 'r', encoding='utf-8', errors='ignore') as df:
                            lines = df.readlines()
                            f.write(f"  Rows: {len(lines)-1 if lines else 0}\n")
                    except:
                        f.write("  [Error reading file]\n")
            
            f.write("\n" + "="*70 + "\n")
            f.write("SCAN COMPLETE\n")
            f.write("="*70 + "\n")
        
        print(f"[+] Summary saved to: {summary_file}")
    
    def test_waf_bypass(self, target_url):
        """Test WAF bypass techniques"""
        print(f"\n[*] Testing WAF bypass on: {target_url}")
        
        output_dir = f'reports/sqlmap_waf_test_{int(time.time())}'
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        
        # Use multiple tamper scripts
        command = [
            self.sqlmap_path,
            '-u', target_url,
            '--batch',
            '--level', '5',
            '--risk', '3',
            '--tamper', 'space2comment,charencode,between,randomcase',
            '--output-dir', output_dir,
            '--threads', '3'
        ]
        
        try:
            print("[*] Starting WAF bypass test...")
            
            with open(f'{output_dir}/waf_test.log', 'w') as log_file:
                process = subprocess.Popen(
                    command,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True
                )
                
                for line in process.stdout:
                    log_file.write(line)
                    
                    if 'tamper' in line.lower() or 'bypass' in line.lower():
                        print(f"    {line.strip()}")
            
            process.wait()
            
            print(f"\n[+] WAF bypass test complete. Results in: {output_dir}")
            
        except Exception as e:
            print(f"[-] Error: {e}")

def main():
    print("[*] SQLMap Integration Tool")
    print("[*] For educational purposes only\n")
    
    if len(sys.argv) < 2:
        print("Usage: python sqlmap_integration.py <target_url>")
        print("Options:")
        print("  --basic      Run basic test")
        print("  --advanced   Run advanced test")
        print("  --waf        Test WAF bypass")
        print("\nExample: python sqlmap_integration.py http://localhost:5000/vulnerable_login --advanced")
        sys.exit(1)
    
    target_url = sys.argv[1]
    mode = 'basic'
    
    # Parse arguments
    for arg in sys.argv[2:]:
        if arg == '--advanced':
            mode = 'advanced'
        elif arg == '--waf':
            mode = 'waf'
        elif arg == '--basic':
            mode = 'basic'
    
    # Initialize SQLMap integration
    sqlmap = SQLMapIntegration()
    
    if not sqlmap.check_installation():
        print("\n[*] Please install SQLMap first:")
        print("    git clone --depth 1 https://github.com/sqlmapproject/sqlmap.git")
        sys.exit(1)
    
    # Run selected mode
    if mode == 'basic':
        sqlmap.run_basic_test(target_url)
    elif mode == 'advanced':
        sqlmap.run_advanced_test(target_url)
    elif mode == 'waf':
        sqlmap.test_waf_bypass(target_url)

if __name__ == "__main__":
    main()