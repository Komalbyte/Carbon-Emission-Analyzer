"""
Safe Code Runner for Carbon Emission Analyzer
Executes Python code safely in a controlled environment.
"""

import subprocess
import tempfile
import os
import signal
import time
from typing import Dict, Any, Optional
import sys


class SafeCodeRunner:
    """Class for safely executing Python code with timeout and resource limits."""
    
    def __init__(self, timeout: int = 30, max_memory_mb: int = 512):
        self.timeout = timeout
        self.max_memory_mb = max_memory_mb
        self.forbidden_modules = {
            'os', 'sys', 'subprocess', 'multiprocessing', 'threading',
            'socket', 'urllib', 'http', 'ftplib', 'smtplib', 'poplib',
            'imaplib', 'nntplib', 'telnetlib', 'gopherlib', 'urllib2',
            'httplib', 'ftplib', 'smtplib', 'poplib', 'imaplib',
            'nntplib', 'telnetlib', 'gopherlib', 'urllib2', 'httplib'
        }
        
    def run_code(self, code: str, input_data: Optional[str] = None) -> Dict[str, Any]:
        """
        Safely run Python code with input validation and execution monitoring.
        
        Args:
            code (str): Python code to execute
            input_data (Optional[str]): Input data for the code
            
        Returns:
            Dict containing execution results
        """
        # Validate code for security
        validation_result = self._validate_code(code)
        if not validation_result["is_safe"]:
            return {
                "success": False,
                "error": f"Code validation failed: {validation_result['reason']}",
                "output": "",
                "execution_time": 0,
                "memory_usage": 0
            }
        
        try:
            # Create temporary file for execution
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
                f.write(self._wrap_code(code, input_data))
                temp_file = f.name
            
            # Execute code
            result = self._execute_code(temp_file)
            
            # Clean up
            try:
                os.unlink(temp_file)
            except:
                pass
            
            return result
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Execution error: {str(e)}",
                "output": "",
                "execution_time": 0,
                "memory_usage": 0
            }
    
    def _validate_code(self, code: str) -> Dict[str, Any]:
        """
        Validate code for security and safety.
        
        Args:
            code (str): Code to validate
            
        Returns:
            Dict containing validation results
        """
        # Check for forbidden imports
        for module in self.forbidden_modules:
            if f"import {module}" in code or f"from {module}" in code:
                return {
                    "is_safe": False,
                    "reason": f"Forbidden module import: {module}"
                }
        
        # Check for potentially dangerous operations
        dangerous_patterns = [
            "eval(", "exec(", "compile(", "__import__", "globals()",
            "locals()", "vars()", "dir()", "type(", "super(",
            "open(", "file(", "raw_input(", "input("
        ]
        
        for pattern in dangerous_patterns:
            if pattern in code:
                return {
                    "is_safe": False,
                    "reason": f"Potentially dangerous operation: {pattern}"
                }
        
        # Check for infinite loops (basic check)
        if "while True:" in code and "break" not in code:
            return {
                "is_safe": False,
                "reason": "Potential infinite loop detected"
            }
        
        # Check for excessive recursion
        if code.count("def ") > 10:
            return {
                "is_safe": False,
                "reason": "Too many function definitions (potential recursion)"
            }
        
        return {"is_safe": True, "reason": "Code passed validation"}
    
    def _wrap_code(self, code: str, input_data: Optional[str] = None) -> str:
        """
        Wrap code with safety measures and input handling.
        
        Args:
            code (str): Original code
            input_data (Optional[str]): Input data
            
        Returns:
            str: Wrapped code
        """
        wrapper = """
import sys
import time
import resource
import signal

# Set resource limits
def set_limits():
    try:
        # Set memory limit (in bytes)
        resource.setrlimit(resource.RLIMIT_AS, ({max_memory_bytes}, {max_memory_bytes}))
        # Set CPU time limit
        resource.setrlimit(resource.RLIMIT_CPU, ({timeout}, {timeout}))
    except:
        pass

# Set timeout handler
def timeout_handler(signum, frame):
    raise TimeoutError("Execution timed out")

# Set up timeout
signal.signal(signal.SIGALRM, timeout_handler)
signal.alarm({timeout})

try:
    set_limits()
    start_time = time.time()
    start_memory = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    
    # User code starts here
{user_code}
    # User code ends here
    
    end_time = time.time()
    end_memory = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    
    execution_time = end_time - start_time
    memory_usage = (end_memory - start_memory) / 1024  # Convert to MB
    
    print(f"\\n=== EXECUTION METRICS ===")
    print(f"Execution time: {{execution_time:.4f}} seconds")
    print(f"Memory usage: {{memory_usage:.2f}} MB")
    print(f"=== END METRICS ===")
    
except Exception as e:
    print(f"\\n=== EXECUTION ERROR ===")
    print(f"Error: {{str(e)}}")
    print(f"=== END ERROR ===")
    sys.exit(1)
finally:
    signal.alarm(0)
""".format(
            max_memory_bytes=self.max_memory_mb * 1024 * 1024,
            timeout=self.timeout,
            user_code=self._indent_code(code)
        )
        
        return wrapper
    
    def _indent_code(self, code: str) -> str:
        """Indent code for proper Python syntax."""
        lines = code.split('\n')
        indented_lines = []
        
        for line in lines:
            if line.strip():  # Skip empty lines
                indented_lines.append('    ' + line)
            else:
                indented_lines.append('')
        
        return '\n'.join(indented_lines)
    
    def _execute_code(self, file_path: str) -> Dict[str, Any]:
        """
        Execute Python code file with monitoring.
        
        Args:
            file_path (str): Path to Python file
            
        Returns:
            Dict containing execution results
        """
        try:
            # Start subprocess
            process = subprocess.Popen(
                [sys.executable, file_path],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                preexec_fn=os.setsid if hasattr(os, 'setsid') else None
            )
            
            # Wait for completion with timeout
            try:
                stdout, stderr = process.communicate(timeout=self.timeout)
            except subprocess.TimeoutExpired:
                # Kill process group if timeout
                if hasattr(os, 'killpg'):
                    os.killpg(os.getpgid(process.pid), signal.SIGTERM)
                else:
                    process.terminate()
                
                process.communicate()
                return {
                    "success": False,
                    "error": f"Execution timed out after {self.timeout} seconds",
                    "output": "",
                    "execution_time": self.timeout,
                    "memory_usage": 0
                }
            
            # Parse output for metrics
            metrics = self._parse_execution_metrics(stdout)
            
            # Check for errors
            if process.returncode != 0:
                return {
                    "success": False,
                    "error": stderr.strip() or "Execution failed with non-zero return code",
                    "output": stdout.strip(),
                    "execution_time": metrics.get("execution_time", 0),
                    "memory_usage": metrics.get("memory_usage", 0)
                }
            
            return {
                "success": True,
                "error": "",
                "output": stdout.strip(),
                "execution_time": metrics.get("execution_time", 0),
                "memory_usage": metrics.get("memory_usage", 0)
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Execution error: {str(e)}",
                "output": "",
                "execution_time": 0,
                "memory_usage": 0
            }
    
    def _parse_execution_metrics(self, output: str) -> Dict[str, float]:
        """
        Parse execution metrics from output.
        
        Args:
            output (str): Program output
            
        Returns:
            Dict containing parsed metrics
        """
        metrics = {"execution_time": 0, "memory_usage": 0}
        
        lines = output.split('\n')
        for line in lines:
            if "Execution time:" in line:
                try:
                    time_str = line.split(':')[1].strip().split()[0]
                    metrics["execution_time"] = float(time_str)
                except:
                    pass
            elif "Memory usage:" in line:
                try:
                    memory_str = line.split(':')[1].strip().split()[0]
                    metrics["memory_usage"] = float(memory_str)
                except:
                    pass
        
        return metrics
    
    def run_comparison(self, original_code: str, optimized_code: str) -> Dict[str, Any]:
        """
        Run comparison between original and optimized code.
        
        Args:
            original_code (str): Original code
            optimized_code (str): Optimized code
            
        Returns:
            Dict containing comparison results
        """
        # Run original code
        original_result = self.run_code(original_code)
        
        # Run optimized code
        optimized_result = self.run_code(optimized_code)
        
        # Calculate improvements
        if original_result["success"] and optimized_result["success"]:
            time_improvement = 0
            memory_improvement = 0
            
            if original_result["execution_time"] > 0:
                time_improvement = (
                    (original_result["execution_time"] - optimized_result["execution_time"]) /
                    original_result["execution_time"] * 100
                )
            
            if original_result["memory_usage"] > 0:
                memory_improvement = (
                    (original_result["memory_usage"] - optimized_result["memory_usage"]) /
                    original_result["memory_usage"] * 100
                )
            
            comparison = {
                "original": original_result,
                "optimized": optimized_result,
                "improvements": {
                    "time_improvement_percent": round(time_improvement, 2),
                    "memory_improvement_percent": round(memory_improvement, 2),
                    "overall_improvement": round((time_improvement + memory_improvement) / 2, 2)
                }
            }
        else:
            comparison = {
                "original": original_result,
                "optimized": optimized_result,
                "improvements": {
                    "time_improvement_percent": 0,
                    "memory_improvement_percent": 0,
                    "overall_improvement": 0
                },
                "error": "One or both code versions failed to execute"
            }
        
        return comparison
