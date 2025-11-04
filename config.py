"""
Configuration file for Carbon Emission Analyzer
Contains default settings and configuration options.
"""

import os
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent
DATA_DIR = PROJECT_ROOT / "data"
CORE_DIR = PROJECT_ROOT / "core"
UTILS_DIR = PROJECT_ROOT / "utils"
TESTS_DIR = PROJECT_ROOT / "tests"

# Default configuration
DEFAULT_CONFIG = {
    # Analysis settings
    "analysis": {
        "enable_profiling": True,
        "enable_optimization": True,
        "timeout_seconds": 30,
        "max_memory_mb": 512
    },
    
    # Emissions calculation
    "emissions": {
        "default_region": "global",
        "default_hardware": "laptop",
        "enable_regional_comparison": True
    },
    
    # Performance profiling
    "profiling": {
        "monitoring_duration": 10,
        "cpu_sampling_interval": 0.1,
        "memory_sampling_interval": 0.1
    },
    
    # Code execution
    "execution": {
        "forbidden_modules": [
            'os', 'sys', 'subprocess', 'multiprocessing', 'threading',
            'socket', 'urllib', 'http', 'ftplib', 'smtplib', 'poplib',
            'imaplib', 'nntplib', 'telnetlib', 'gopherlib', 'urllib2',
            'httplib', 'ftplib', 'smtplib', 'poplib', 'imaplib',
            'nntplib', 'telnetlib', 'gopherlib', 'urllib2', 'httplib'
        ],
        "max_function_definitions": 10,
        "max_loop_depth": 5
    },
    
    # Report generation
    "reports": {
        "default_format": "pdf",
        "include_code_examples": True,
        "include_optimization_plan": True,
        "include_emissions_breakdown": True
    },
    
    # UI settings
    "ui": {
        "theme": "light",
        "page_title": "🌱 Carbon Emission Analyzer",
        "page_icon": "🌱",
        "layout": "wide",
        "initial_sidebar_state": "expanded"
    }
}

# Hardware specifications (watts)
HARDWARE_SPECS = {
    "laptop": {
        "idle_watts": 8.0,
        "load_watts": 45.0,
        "efficiency_factor": 0.80
    },
    "desktop": {
        "idle_watts": 15.0,
        "load_watts": 95.0,
        "efficiency_factor": 0.85
    },
    "server": {
        "idle_watts": 50.0,
        "load_watts": 200.0,
        "efficiency_factor": 0.90
    }
}

# Memory specifications (watts per GB)
MEMORY_SPECS = {
    "ddr4": {
        "watts_per_gb": 0.5,
        "efficiency_factor": 0.95
    },
    "ddr5": {
        "watts_per_gb": 0.4,
        "efficiency_factor": 0.97
    }
}

# Algorithm complexity penalties
COMPLEXITY_PENALTIES = {
    "O(1)": 1.0,
    "O(log n)": 1.2,
    "O(n)": 1.5,
    "O(n log n)": 2.0,
    "O(n²)": 4.0,
    "O(n³)": 8.0,
    "O(2ⁿ)": 16.0
}

# Inefficient pattern detection
INEFFICIENT_PATTERNS = {
    "bubble_sort": {
        "complexity": "O(n²)",
        "penalty": 4.0,
        "alternative": "merge_sort",
        "improvement": "O(n log n)",
        "description": "Bubble sort algorithm with quadratic complexity"
    },
    "nested_loops": {
        "complexity": "O(n²)",
        "penalty": 3.0,
        "alternative": "vectorization",
        "improvement": "O(n)",
        "description": "Nested loop structures that can be optimized"
    },
    "recursive_fibonacci": {
        "complexity": "O(2ⁿ)",
        "penalty": 16.0,
        "alternative": "iterative_fibonacci",
        "improvement": "O(n)",
        "description": "Recursive Fibonacci implementation with exponential complexity"
    }
}

# Environmental equivalents (for emissions visualization)
ENVIRONMENTAL_EQUIVALENTS = {
    "car_km": 2.3,        # Average car emissions per kg CO2
    "tree_days": 0.5,      # Tree absorption rate per kg CO2
    "lightbulb_hours": 0.4, # LED bulb equivalent per kg CO2
    "smartphone_charge": 0.8, # Smartphone charging per kg CO2
    "coffee_cups": 0.3     # Coffee production per kg CO2
}

# File extensions supported
SUPPORTED_FILE_EXTENSIONS = [".py"]

# Maximum file size (in bytes) for analysis
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

# Logging configuration
LOGGING_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "file": "carbon_analyzer.log"
}

# Performance thresholds
PERFORMANCE_THRESHOLDS = {
    "execution_time": {
        "excellent": 0.1,   # seconds
        "good": 1.0,
        "fair": 5.0,
        "poor": 10.0
    },
    "cpu_usage": {
        "excellent": 20,    # percentage
        "good": 50,
        "fair": 80,
        "poor": 100
    },
    "memory_usage": {
        "excellent": 100,   # MB
        "good": 500,
        "fair": 1000,
        "poor": 2000
    }
}

# Optimization score thresholds
OPTIMIZATION_SCORE_THRESHOLDS = {
    "excellent": 80,
    "good": 60,
    "fair": 40,
    "poor": 20
}

def get_config():
    """Get the current configuration."""
    return DEFAULT_CONFIG.copy()

def update_config(new_config):
    """Update the configuration with new values."""
    global DEFAULT_CONFIG
    
    def deep_update(d, u):
        for k, v in u.items():
            if isinstance(v, dict):
                d[k] = deep_update(d.get(k, {}), v)
            else:
                d[k] = v
        return d
    
    DEFAULT_CONFIG = deep_update(DEFAULT_CONFIG, new_config)
    return DEFAULT_CONFIG

def get_hardware_specs(hardware_type):
    """Get hardware specifications for a given type."""
    return HARDWARE_SPECS.get(hardware_type, HARDWARE_SPECS["laptop"])

def get_memory_specs(memory_type):
    """Get memory specifications for a given type."""
    return MEMORY_SPECS.get(memory_type, MEMORY_SPECS["ddr4"])

def get_complexity_penalty(complexity):
    """Get penalty for a given algorithm complexity."""
    return COMPLEXITY_PENALTIES.get(complexity, 1.0)

def get_inefficient_pattern(pattern_name):
    """Get information about an inefficient pattern."""
    return INEFFICIENT_PATTERNS.get(pattern_name, {})

def get_environmental_equivalent(emission_type):
    """Get environmental equivalent factor for a given type."""
    return ENVIRONMENTAL_EQUIVALENTS.get(emission_type, 1.0)

def get_performance_threshold(metric, level):
    """Get performance threshold for a given metric and level."""
    return PERFORMANCE_THRESHOLDS.get(metric, {}).get(level, 0)

def get_optimization_score_threshold(level):
    """Get optimization score threshold for a given level."""
    return OPTIMIZATION_SCORE_THRESHOLDS.get(level, 0)

def is_file_supported(filename):
    """Check if a file is supported for analysis."""
    return any(filename.endswith(ext) for ext in SUPPORTED_FILE_EXTENSIONS)

def is_file_size_valid(file_size):
    """Check if a file size is within acceptable limits."""
    return file_size <= MAX_FILE_SIZE



