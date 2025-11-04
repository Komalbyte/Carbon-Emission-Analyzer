"""
Performance Profiler for Carbon Emission Analyzer
Measures runtime, CPU usage, and memory consumption of code execution.
"""

import time
import psutil
import os
import subprocess
import tempfile
from typing import Dict, Any, Optional
import json
from memory_profiler import profile
import threading
import signal


class PerformanceProfiler:
    """Class for profiling code performance and resource usage."""
    
    def __init__(self):
        self.process = psutil.Process()
        self.start_time = None
        self.start_cpu_percent = None
        self.start_memory_info = None
        
    def start_profiling(self):
        """Start profiling session."""
        self.start_time = time.time()
        self.start_cpu_percent = self.process.cpu_percent()
        self.start_memory_info = self.process.memory_info()
        
    def stop_profiling(self) -> Dict[str, Any]:
        """Stop profiling and return results."""
        if not self.start_time:
            return {}
            
        end_time = time.time()
        end_cpu_percent = self.process.cpu_percent()
        end_memory_info = self.process.memory_info()
        
        # Calculate metrics
        execution_time = end_time - self.start_time
        cpu_usage = (end_cpu_percent + self.start_cpu_percent) / 2
        memory_usage = end_memory_info.rss - self.start_memory_info.rss
        
        return {
            "execution_time": execution_time,
            "cpu_usage_percent": cpu_usage,
            "memory_usage_bytes": memory_usage,
            "memory_usage_mb": memory_usage / (1024 * 1024),
            "peak_memory_mb": self.process.memory_info().rss / (1024 * 1024)
        }
    
    def profile_code_execution(self, code: str, timeout: int = 30) -> Dict[str, Any]:
        """
        Profile code execution with safety measures.
        
        Args:
            code (str): Python code to execute
            timeout (int): Maximum execution time in seconds
            
        Returns:
            Dict containing profiling results
        """
        try:
            # Create temporary file for code execution
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
                f.write(code)
                temp_file = f.name
            
            # Start profiling
            self.start_profiling()
            
            # Execute code with timeout
            result = self._execute_with_timeout(temp_file, timeout)
            
            # Stop profiling
            profiling_results = self.stop_profiling()
            
            # Clean up
            os.unlink(temp_file)
            
            # Combine results
            return {
                "success": True,
                "output": result.get("output", ""),
                "error": result.get("error", ""),
                "profiling": profiling_results
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "profiling": {}
            }
    
    def _execute_with_timeout(self, file_path: str, timeout: int) -> Dict[str, str]:
        """Execute Python file with timeout protection."""
        try:
            # Start subprocess
            process = subprocess.Popen(
                ['python', file_path],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
            # Wait for completion with timeout
            stdout, stderr = process.communicate(timeout=timeout)
            
            return {
                "output": stdout,
                "error": stderr,
                "return_code": process.returncode
            }
            
        except subprocess.TimeoutExpired:
            # Kill process if it exceeds timeout
            process.kill()
            process.communicate()
            return {
                "output": "",
                "error": f"Execution timed out after {timeout} seconds",
                "return_code": -1
            }
        except Exception as e:
            return {
                "output": "",
                "error": str(e),
                "return_code": -1
            }
    
    def get_system_info(self) -> Dict[str, Any]:
        """Get current system information."""
        try:
            cpu_info = {
                "cpu_count": psutil.cpu_count(),
                "cpu_freq": psutil.cpu_freq()._asdict() if psutil.cpu_freq() else {},
                "cpu_percent": psutil.cpu_percent(interval=1),
                "cpu_stats": psutil.cpu_stats()._asdict()
            }
        except:
            cpu_info = {}
        
        try:
            memory_info = {
                "total": psutil.virtual_memory().total,
                "available": psutil.virtual_memory().available,
                "percent": psutil.virtual_memory().percent,
                "used": psutil.virtual_memory().used
            }
        except:
            memory_info = {}
        
        try:
            disk_info = {
                "total": psutil.disk_usage('/').total,
                "used": psutil.disk_usage('/').used,
                "free": psutil.disk_usage('/').free,
                "percent": psutil.disk_usage('/').percent
            }
        except:
            disk_info = {}
        
        return {
            "cpu": cpu_info,
            "memory": memory_info,
            "disk": disk_info,
            "platform": {
                "system": os.name,
                "platform": os.sys.platform,
                "python_version": os.sys.version
            }
        }
    
    def monitor_resources_during_execution(self, code: str, duration: int = 10) -> Dict[str, Any]:
        """
        Monitor resource usage during code execution.
        
        Args:
            code (str): Code to execute
            duration (int): Monitoring duration in seconds
            
        Returns:
            Dict containing resource monitoring results
        """
        monitoring_data = {
            "cpu_usage": [],
            "memory_usage": [],
            "timestamps": []
        }
        
        def monitor_loop():
            start_time = time.time()
            while time.time() - start_time < duration:
                try:
                    cpu_percent = psutil.cpu_percent(interval=0.1)
                    memory_info = psutil.virtual_memory()
                    
                    monitoring_data["cpu_usage"].append(cpu_percent)
                    monitoring_data["memory_usage"].append(memory_info.percent)
                    monitoring_data["timestamps"].append(time.time() - start_time)
                    
                except Exception:
                    break
        
        # Start monitoring in separate thread
        monitor_thread = threading.Thread(target=monitor_loop)
        monitor_thread.daemon = True
        monitor_thread.start()
        
        # Execute code
        execution_result = self.profile_code_execution(code)
        
        # Wait for monitoring to complete
        monitor_thread.join()
        
        # Calculate statistics
        if monitoring_data["cpu_usage"]:
            monitoring_data["cpu_stats"] = {
                "min": min(monitoring_data["cpu_usage"]),
                "max": max(monitoring_data["cpu_usage"]),
                "avg": sum(monitoring_data["cpu_usage"]) / len(monitoring_data["cpu_usage"])
            }
        
        if monitoring_data["memory_usage"]:
            monitoring_data["memory_stats"] = {
                "min": min(monitoring_data["memory_usage"]),
                "max": max(monitoring_data["memory_usage"]),
                "avg": sum(monitoring_data["memory_usage"]) / len(monitoring_data["memory_usage"])
            }
        
        return {
            "execution": execution_result,
            "monitoring": monitoring_data
        }
    
    def calculate_performance_score(self, profiling_results: Dict[str, Any]) -> Dict[str, Any]:
        """
        Calculate performance score based on profiling results.
        
        Args:
            profiling_results (Dict): Results from profiling
            
        Returns:
            Dict containing performance score and metrics
        """
        if not profiling_results or "profiling" not in profiling_results:
            return {"score": 0, "metrics": {}}
        
        profiling = profiling_results["profiling"]
        
        # Base score starts at 100
        score = 100
        
        # Penalize long execution time
        execution_time = profiling.get("execution_time", 0)
        if execution_time > 10:
            score -= 30
        elif execution_time > 5:
            score -= 20
        elif execution_time > 1:
            score -= 10
        
        # Penalize high CPU usage
        cpu_usage = profiling.get("cpu_usage_percent", 0)
        if cpu_usage > 80:
            score -= 25
        elif cpu_usage > 50:
            score -= 15
        elif cpu_usage > 20:
            score -= 5
        
        # Penalize high memory usage
        memory_mb = profiling.get("memory_usage_mb", 0)
        if memory_mb > 1000:
            score -= 25
        elif memory_mb > 500:
            score -= 15
        elif memory_mb > 100:
            score -= 5
        
        # Ensure score is within bounds
        score = max(0, min(100, score))
        
        return {
            "score": score,
            "metrics": {
                "execution_time_score": max(0, 100 - (execution_time * 10)),
                "cpu_efficiency_score": max(0, 100 - cpu_usage),
                "memory_efficiency_score": max(0, 100 - (memory_mb / 10))
            }
        }


class MemoryProfiler:
    """Specialized memory profiling using memory_profiler."""
    
    @staticmethod
    def profile_memory_usage(func):
        """Decorator to profile memory usage of a function."""
        return profile(func)
    
    @staticmethod
    def get_memory_usage_info() -> Dict[str, Any]:
        """Get current memory usage information."""
        try:
            process = psutil.Process()
            memory_info = process.memory_info()
            
            return {
                "rss_mb": memory_info.rss / (1024 * 1024),
                "vms_mb": memory_info.vms / (1024 * 1024),
                "percent": process.memory_percent(),
                "available_system_mb": psutil.virtual_memory().available / (1024 * 1024)
            }
        except Exception as e:
            return {"error": str(e)}
