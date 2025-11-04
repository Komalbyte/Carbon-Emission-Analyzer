#!/usr/bin/env python3
"""
Demo script for Carbon Emission Analyzer
This script demonstrates the core functionality of the analyzer.
"""

import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core.analyzer import CodeAnalyzer
from core.profiler import PerformanceProfiler
from core.emissions import CarbonEmissionsCalculator
from core.optimizer import CodeOptimizer


def demo_bubble_sort_analysis():
    """Demo: Analyze bubble sort algorithm."""
    print("🔍 Demo 1: Bubble Sort Analysis")
    print("=" * 50)
    
    # Sample bubble sort code
    bubble_sort_code = """
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

# Test the function
arr = [64, 34, 25, 12, 22, 11, 90]
sorted_arr = bubble_sort(arr)
print("Sorted array:", sorted_arr)
"""
    
    # Analyze the code
    analyzer = CodeAnalyzer()
    results = analyzer.analyze_code(bubble_sort_code)
    
    print(f"✅ Syntax Valid: {results['syntax_valid']}")
    print(f"📊 Optimization Score: {results['optimization_score']}/100")
    print(f"🌱 Emissions Multiplier: {results['estimated_emissions_multiplier']}x")
    
    # Show detected patterns
    patterns = results['pattern_analysis']
    print(f"🔍 Bubble Sort Detected: {patterns['bubble_sort_detected']}")
    print(f"🔄 Nested Loops Detected: {patterns['nested_loops_detected']}")
    
    # Show suggestions
    suggestions = analyzer.generate_suggestions(results)
    print("\n💡 Optimization Suggestions:")
    for suggestion in suggestions:
        print(f"  • {suggestion}")
    
    print("\n" + "=" * 50)


def demo_optimized_sort_analysis():
    """Demo: Analyze optimized sorting."""
    print("🚀 Demo 2: Optimized Sort Analysis")
    print("=" * 50)
    
    # Sample optimized code
    optimized_code = """
def optimized_sort(arr):
    return sorted(arr)

# Test the function
arr = [64, 34, 25, 12, 22, 11, 90]
sorted_arr = optimized_sort(arr)
print("Sorted array:", sorted_arr)
"""
    
    # Analyze the code
    analyzer = CodeAnalyzer()
    results = analyzer.analyze_code(optimized_code)
    
    print(f"✅ Syntax Valid: {results['syntax_valid']}")
    print(f"📊 Optimization Score: {results['optimization_score']}/100")
    print(f"🌱 Emissions Multiplier: {results['estimated_emissions_multiplier']}x")
    
    # Show detected patterns
    patterns = results['pattern_analysis']
    print(f"🔍 Bubble Sort Detected: {patterns['bubble_sort_detected']}")
    print(f"🔄 Nested Loops Detected: {patterns['nested_loops_detected']}")
    
    print("\n" + "=" * 50)


def demo_complexity_comparison():
    """Demo: Compare different algorithm complexities."""
    print("⚖️ Demo 3: Algorithm Complexity Comparison")
    print("=" * 50)
    
    # Different algorithms with varying complexity
    algorithms = {
        "O(1) - Constant": "def constant_time():\n    return 42",
        "O(n) - Linear": "def linear_time(n):\n    for i in range(n):\n        pass",
        "O(n²) - Quadratic": "def quadratic_time(n):\n    for i in range(n):\n        for j in range(n):\n            pass",
        "O(2ⁿ) - Exponential": "def exponential_time(n):\n    if n <= 1:\n        return n\n    return exponential_time(n-1) + exponential_time(n-2)"
    }
    
    analyzer = CodeAnalyzer()
    
    for name, code in algorithms.items():
        print(f"\n🔍 Analyzing: {name}")
        results = analyzer.analyze_code(code)
        print(f"  📊 Optimization Score: {results['optimization_score']}/100")
        print(f"  🌱 Emissions Multiplier: {results['estimated_emissions_multiplier']}x")
    
    print("\n" + "=" * 50)


def demo_emissions_calculation():
    """Demo: Carbon emissions calculation."""
    print("🌍 Demo 4: Carbon Emissions Calculation")
    print("=" * 50)
    
    # Sample performance metrics
    execution_time = 2.5  # seconds
    cpu_usage = 75.0      # percentage
    memory_usage = 256.0  # MB
    
    # Calculate emissions for different regions
    regions = ["global", "us", "europe"]
    
    for region in regions:
        calculator = CarbonEmissionsCalculator(region)
        emissions = calculator.calculate_emissions(
            execution_time, cpu_usage, memory_usage, "laptop"
        )
        
        print(f"\n🌍 Region: {region.title()}")
        print(f"  ⚡ Energy Consumption: {emissions['total_energy_kwh']:.6f} kWh")
        print(f"  🌱 CO₂ Emissions: {emissions['total_emissions_g_co2']:.4f} g CO₂")
        
        # Show environmental equivalents
        equivalents = emissions['equivalents']
        print(f"  🚗 Car Equivalent: {equivalents['car_km']:.2f} km")
        print(f"  🌳 Tree Absorption: {equivalents['tree_days']:.1f} days")
    
    print("\n" + "=" * 50)


def demo_optimization_plan():
    """Demo: Generate optimization plan."""
    print("📋 Demo 5: Optimization Plan Generation")
    print("=" * 50)
    
    # Sample inefficient code
    inefficient_code = """
def inefficient_matrix_multiply(a, b):
    result = [[0 for _ in range(len(b[0]))] for _ in range(len(a))]
    for i in range(len(a)):
        for j in range(len(b[0])):
            for k in range(len(b)):
                result[i][j] += a[i][k] * b[k][j]
    return result

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
"""
    
    # Analyze and generate optimization plan
    analyzer = CodeAnalyzer()
    optimizer = CodeOptimizer()
    
    results = analyzer.analyze_code(inefficient_code)
    optimization_analysis = optimizer.analyze_optimization_potential(results)
    plan = optimizer.generate_optimization_plan(results)
    
    print(f"📊 Current Score: {plan['summary']['current_score']}/100")
    print(f"🎯 Target Score: {plan['summary']['target_score']}/100")
    print(f"🚀 Overall Potential: {plan['summary']['overall_potential']}")
    print(f"🌱 Estimated Emissions Reduction: {plan['summary']['estimated_emissions_reduction']}%")
    
    print(f"\n⏱️ Timeline: {plan['timeline']['estimated_weeks']} weeks")
    print(f"💪 Total Effort: {plan['timeline']['total_effort_hours']} hours")
    
    print("\n📋 Implementation Phases:")
    for phase in plan['phases']:
        print(f"  Phase {phase['phase']}: {phase['name']}")
        print(f"    Duration: {phase['duration']}")
        print(f"    Expected Impact: {phase['expected_impact']}")
    
    print("\n" + "=" * 50)


def main():
    """Run all demos."""
    print("🌱 Carbon Emission Analyzer for Code - Demo Suite")
    print("=" * 60)
    print("This demo showcases the key features of the analyzer.\n")
    
    try:
        demo_bubble_sort_analysis()
        demo_optimized_sort_analysis()
        demo_complexity_comparison()
        demo_emissions_calculation()
        demo_optimization_plan()
        
        print("\n🎉 Demo completed successfully!")
        print("\n💡 Key Takeaways:")
        print("  • Inefficient algorithms (O(n²), O(2ⁿ)) have higher emissions")
        print("  • Built-in functions are often more efficient")
        print("  • Code optimization can reduce carbon footprint by 40-90%")
        print("  • Different regions have varying emission factors")
        
    except Exception as e:
        print(f"\n❌ Demo failed with error: {str(e)}")
        print("Make sure all dependencies are installed and modules are accessible.")


if __name__ == "__main__":
    main()



