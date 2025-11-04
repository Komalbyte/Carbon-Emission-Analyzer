"""
Code Optimizer for Carbon Emission Analyzer
Provides specific suggestions for improving code efficiency and reducing carbon emissions.
"""

from typing import Dict, List, Any, Tuple
import re


class CodeOptimizer:
    """Main class for providing code optimization suggestions."""
    
    def __init__(self):
        self.optimization_patterns = self._initialize_optimization_patterns()
        self.code_examples = self._initialize_code_examples()
    
    def _initialize_optimization_patterns(self) -> Dict[str, Dict[str, Any]]:
        """Initialize optimization patterns and their solutions."""
        return {
            "bubble_sort": {
                "description": "Bubble sort algorithm with O(n²) complexity",
                "impact": "High - Can be 10-100x slower than optimized alternatives",
                "solutions": [
                    "Use Python's built-in sorted() function",
                    "Implement merge sort (O(n log n))",
                    "Use NumPy's sort() for numerical data",
                    "Consider quicksort for general-purpose sorting"
                ],
                "emissions_reduction": "50-90% reduction in execution time and emissions"
            },
            "nested_loops": {
                "description": "Nested loop structures that can be optimized",
                "impact": "Medium to High - Quadratic or cubic complexity",
                "solutions": [
                    "Use NumPy vectorization",
                    "Apply list comprehensions",
                    "Use built-in functions like map(), filter()",
                    "Consider parallel processing for large datasets"
                ],
                "emissions_reduction": "30-80% reduction depending on optimization"
            },
            "recursive_fibonacci": {
                "description": "Recursive Fibonacci implementation with exponential complexity",
                "impact": "Very High - Exponential growth in execution time",
                "solutions": [
                    "Use iterative approach (O(n))",
                    "Implement memoization (O(n))",
                    "Use closed-form formula for small numbers",
                    "Consider matrix exponentiation for large numbers"
                ],
                "emissions_reduction": "90-99% reduction for large numbers"
            },
            "inefficient_data_structures": {
                "description": "Use of inefficient data structures for the task",
                "impact": "Medium - Can significantly impact performance",
                "solutions": [
                    "Use sets for membership testing instead of lists",
                    "Use dictionaries for lookups instead of linear search",
                    "Use NumPy arrays for numerical operations",
                    "Consider using collections.deque for queue operations"
                ],
                "emissions_reduction": "20-70% reduction depending on usage patterns"
            },
            "unnecessary_computations": {
                "description": "Repeated or unnecessary computations",
                "impact": "Low to Medium - Wastes CPU cycles",
                "solutions": [
                    "Cache results of expensive computations",
                    "Move invariant calculations outside loops",
                    "Use generators for large datasets",
                    "Implement lazy evaluation where appropriate"
                ],
                "emissions_reduction": "10-50% reduction depending on optimization"
            }
        }
    
    def _initialize_code_examples(self) -> Dict[str, Dict[str, str]]:
        """Initialize before/after code examples for common optimizations."""
        return {
            "bubble_sort": {
                "before": """def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr""",
                "after": """# Option 1: Built-in sort (most efficient)
def optimized_sort(arr):
    return sorted(arr)

# Option 2: Merge sort implementation
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result"""
            },
            "nested_loops": {
                "before": """def matrix_multiply(a, b):
    result = [[0 for _ in range(len(b[0]))] for _ in range(len(a))]
    for i in range(len(a)):
        for j in range(len(b[0])):
            for k in range(len(b)):
                result[i][j] += a[i][k] * b[k][j]
    return result""",
                "after": """# Option 1: NumPy vectorization (most efficient)
import numpy as np

def optimized_matrix_multiply(a, b):
    return np.dot(a, b)

# Option 2: List comprehension (more Pythonic)
def matrix_multiply_list_comp(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) 
             for j in range(len(b[0]))] 
            for i in range(len(a))]"""
            },
            "recursive_fibonacci": {
                "before": """def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)""",
                "after": """# Option 1: Iterative approach (most efficient)
def fibonacci_iterative(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

# Option 2: Memoization
def fibonacci_memo(n, memo={}):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fibonacci_memo(n-1, memo) + fibonacci_memo(n-2, memo)
    return memo[n]"""
            }
        }
    
    def analyze_optimization_potential(self, analysis_results: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze the potential for code optimization.
        
        Args:
            analysis_results (Dict): Results from code analysis
            
        Returns:
            Dict containing optimization analysis
        """
        optimization_analysis = {
            "overall_potential": "Low",
            "estimated_emissions_reduction": 0.0,
            "priority_areas": [],
            "quick_wins": [],
            "detailed_recommendations": [],
            "code_examples": {}
        }
        
        # Analyze patterns and calculate potential
        patterns = analysis_results.get("pattern_analysis", {})
        algorithms = analysis_results.get("algorithm_analysis", {})
        optimization_score = analysis_results.get("optimization_score", 100)
        
        total_potential = 0
        priority_areas = []
        
        # Check each pattern for optimization potential
        for pattern_name, detected in patterns.items():
            if detected and pattern_name in self.optimization_patterns:
                pattern_info = self.optimization_patterns[pattern_name]
                priority_areas.append({
                    "pattern": pattern_name,
                    "description": pattern_info["description"],
                    "impact": pattern_info["impact"],
                    "emissions_reduction": pattern_info["emissions_reduction"],
                    "solutions": pattern_info["solutions"]
                })
                
                # Add code examples if available
                if pattern_name in self.code_examples:
                    optimization_analysis["code_examples"][pattern_name] = self.code_examples[pattern_name]
                
                # Estimate emissions reduction
                if "50-90%" in pattern_info["emissions_reduction"]:
                    total_potential += 70
                elif "30-80%" in pattern_info["emissions_reduction"]:
                    total_potential += 55
                elif "90-99%" in pattern_info["emissions_reduction"]:
                    total_potential += 95
                else:
                    total_potential += 30
        
        # Determine overall potential
        if total_potential > 80:
            optimization_analysis["overall_potential"] = "Very High"
        elif total_potential > 60:
            optimization_analysis["overall_potential"] = "High"
        elif total_potential > 40:
            optimization_analysis["overall_potential"] = "Medium"
        elif total_potential > 20:
            optimization_analysis["overall_potential"] = "Low"
        else:
            optimization_analysis["overall_potential"] = "Very Low"
        
        optimization_analysis["priority_areas"] = priority_areas
        optimization_analysis["estimated_emissions_reduction"] = min(total_potential, 95)
        
        # Generate detailed recommendations
        optimization_analysis["detailed_recommendations"] = self._generate_detailed_recommendations(
            analysis_results, priority_areas
        )
        
        # Identify quick wins
        optimization_analysis["quick_wins"] = self._identify_quick_wins(priority_areas)
        
        return optimization_analysis
    
    def _generate_detailed_recommendations(
        self, 
        analysis_results: Dict[str, Any], 
        priority_areas: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """Generate detailed optimization recommendations."""
        recommendations = []
        
        for area in priority_areas:
            pattern_name = area["pattern"]
            
            recommendation = {
                "title": f"Optimize {pattern_name.replace('_', ' ').title()}",
                "description": area["description"],
                "impact": area["impact"],
                "emissions_reduction": area["emissions_reduction"],
                "solutions": area["solutions"],
                "implementation_difficulty": self._assess_implementation_difficulty(pattern_name),
                "estimated_time_savings": self._estimate_time_savings(pattern_name),
                "code_examples": self.code_examples.get(pattern_name, {})
            }
            
            recommendations.append(recommendation)
        
        # Add general recommendations based on optimization score
        optimization_score = analysis_results.get("optimization_score", 100)
        if optimization_score < 50:
            recommendations.append({
                "title": "General Code Optimization",
                "description": "Code has significant optimization opportunities",
                "impact": "High",
                "emissions_reduction": "20-60% overall improvement",
                "solutions": [
                    "Review and refactor complex functions",
                    "Optimize data structures usage",
                    "Implement caching strategies",
                    "Consider parallel processing for large datasets"
                ],
                "implementation_difficulty": "Medium",
                "estimated_time_savings": "Significant",
                "code_examples": {}
            })
        
        return recommendations
    
    def _assess_implementation_difficulty(self, pattern_name: str) -> str:
        """Assess the difficulty of implementing optimizations."""
        difficulty_map = {
            "bubble_sort": "Easy",
            "nested_loops": "Medium",
            "recursive_fibonacci": "Easy",
            "inefficient_data_structures": "Medium",
            "unnecessary_computations": "Easy"
        }
        
        return difficulty_map.get(pattern_name, "Medium")
    
    def _estimate_time_savings(self, pattern_name: str) -> str:
        """Estimate time savings from optimization."""
        savings_map = {
            "bubble_sort": "10-100x faster",
            "nested_loops": "3-10x faster",
            "recursive_fibonacci": "100-1000x faster for large numbers",
            "inefficient_data_structures": "2-20x faster",
            "unnecessary_computations": "1.5-5x faster"
        }
        
        return savings_map.get(pattern_name, "2-5x faster")
    
    def _identify_quick_wins(self, priority_areas: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Identify optimization opportunities that are easy to implement."""
        quick_wins = []
        
        for area in priority_areas:
            pattern_name = area["pattern"]
            difficulty = self._assess_implementation_difficulty(pattern_name)
            
            if difficulty == "Easy":
                quick_wins.append({
                    "pattern": pattern_name,
                    "description": area["description"],
                    "emissions_reduction": area["emissions_reduction"],
                    "implementation_time": "5-15 minutes",
                    "effort_level": "Low"
                })
        
        return quick_wins
    
    def generate_optimization_plan(self, analysis_results: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate a comprehensive optimization plan.
        
        Args:
            analysis_results (Dict): Results from code analysis
            
        Returns:
            Dict containing optimization plan
        """
        optimization_analysis = self.analyze_optimization_potential(analysis_results)
        
        plan = {
            "summary": {
                "current_score": analysis_results.get("optimization_score", 100),
                "target_score": 90,
                "overall_potential": optimization_analysis["overall_potential"],
                "estimated_emissions_reduction": optimization_analysis["estimated_emissions_reduction"]
            },
            "phases": self._create_optimization_phases(optimization_analysis),
            "timeline": self._estimate_timeline(optimization_analysis),
            "resources_needed": self._identify_resources_needed(optimization_analysis),
            "success_metrics": self._define_success_metrics(optimization_analysis)
        }
        
        return plan
    
    def _create_optimization_phases(self, optimization_analysis: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Create phases for the optimization plan."""
        phases = []
        
        # Phase 1: Quick Wins
        if optimization_analysis["quick_wins"]:
            phases.append({
                "phase": 1,
                "name": "Quick Wins",
                "duration": "1-2 hours",
                "tasks": [
                    f"Implement {win['pattern'].replace('_', ' ')} optimization" 
                    for win in optimization_analysis["quick_wins"]
                ],
                "expected_impact": "Immediate 20-40% improvement"
            })
        
        # Phase 2: Medium Priority
        medium_priority = [
            area for area in optimization_analysis["priority_areas"]
            if self._assess_implementation_difficulty(area["pattern"]) == "Medium"
        ]
        
        if medium_priority:
            phases.append({
                "phase": 2,
                "name": "Medium Priority Optimizations",
                "duration": "4-8 hours",
                "tasks": [
                    f"Refactor {area['pattern'].replace('_', ' ')} implementation"
                    for area in medium_priority
                ],
                "expected_impact": "Additional 30-60% improvement"
            })
        
        # Phase 3: Advanced Optimizations
        phases.append({
            "phase": 3,
            "name": "Advanced Optimizations",
            "duration": "8-16 hours",
            "tasks": [
                "Implement caching strategies",
                "Optimize data structures",
                "Add performance monitoring",
                "Consider parallel processing"
            ],
            "expected_impact": "Final 10-20% improvement"
        })
        
        return phases
    
    def _estimate_timeline(self, optimization_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Estimate timeline for optimization implementation."""
        total_hours = 0
        for phase in optimization_analysis.get("phases", []):
            duration_str = phase.get("duration", "0 hours")
            if "hours" in duration_str:
                hours = int(duration_str.split()[0])
                total_hours += hours
        
        return {
            "total_effort_hours": total_hours,
            "estimated_weeks": max(1, total_hours // 20),  # Assuming 20 hours/week
            "recommended_schedule": "2-3 hours per day for optimal progress",
            "milestones": [
                f"Week 1: Complete Phase 1 (Quick Wins)",
                f"Week 2-3: Complete Phase 2 (Medium Priority)",
                f"Week 4-5: Complete Phase 3 (Advanced Optimizations)"
            ]
        }
    
    def _identify_resources_needed(self, optimization_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Identify resources needed for optimization."""
        return {
            "developer_skills": [
                "Python programming",
                "Algorithm optimization",
                "Performance profiling",
                "Data structures knowledge"
            ],
            "tools": [
                "Performance profiler (cProfile, memory_profiler)",
                "Code analysis tools (pylint, black)",
                "Version control (Git)",
                "Testing framework (pytest)"
            ],
            "external_libraries": [
                "NumPy (for vectorization)",
                "Pandas (for data operations)",
                "Numba (for JIT compilation)",
                "Cython (for performance-critical sections)"
            ]
        }
    
    def _define_success_metrics(self, optimization_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Define success metrics for optimization."""
        return {
            "performance_metrics": [
                "Execution time reduction",
                "Memory usage reduction",
                "CPU usage optimization",
                "Carbon emissions reduction"
            ],
            "code_quality_metrics": [
                "Optimization score improvement",
                "Code complexity reduction",
                "Maintainability improvement",
                "Readability enhancement"
            ],
            "target_values": {
                "execution_time": "50-90% reduction",
                "memory_usage": "30-70% reduction",
                "carbon_emissions": "40-80% reduction",
                "optimization_score": "90+ (from current score)"
            }
        }
