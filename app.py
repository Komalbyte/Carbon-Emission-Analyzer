"""
Carbon Emission Analyzer for Code - Main Application
A Streamlit web application for analyzing code performance and carbon emissions.
"""

import pandas as pd
from datetime import datetime
import os
import sys
import ast
import time
import psutil
import subprocess
import tempfile

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Page configuration
st.set_page_config(
    page_title="🌱 Carbon Emission Analyzer",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

def main():
    """Main application function."""
    
    # Header
    st.title("🌱 Carbon Emission Analyzer")
    st.markdown("### Analyze your code's carbon footprint and get optimization suggestions")
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        num_runs = st.slider(
            "Number of runs for averaging:",
            min_value=1,
            max_value=20,
            value=5,
            step=1,
            help="More runs = more accurate but slower. Recommended: 5-10 runs"
        )
        st.caption(f"Results will be averaged over {num_runs} run(s)")
    
    # Main content area - single page interface
    render_main_interface(num_runs)

def render_main_interface(num_runs=5):
    """Render the main interface."""
    
    st.markdown("---")
    
    # Code input section
    st.subheader("📝 Enter Your Python Code")
    
    # Code input area
    code = st.text_area(
        "Python Code:",
        height=300,
        placeholder="""# Example: Inefficient bubble sort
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
print("Sorted array:", sorted_arr)""",
        help="Paste your Python code here to analyze its carbon emissions and get optimization suggestions."
    )
    
    # File upload option
    uploaded_file = st.file_uploader(
        "Or upload a Python file:",
        type=['py'],
        help="Upload a .py file to analyze"
    )
    
    if uploaded_file is not None:
        code = uploaded_file.getvalue().decode("utf-8")
        st.text_area("Uploaded Code:", value=code, height=200, disabled=True)
    
    # Analysis button
    if st.button("🚀 Analyze Code", type="primary", use_container_width=True):
        if code.strip():
            with st.spinner(f"Analyzing your code (running {num_runs} time(s))..."):
                # Perform analysis
                analysis_results = perform_code_analysis(code, num_runs)
                
                # Store results in session state
                st.session_state.analysis_results = analysis_results
                st.session_state.code = code
                
                st.success("Analysis completed!")
                st.balloons()
        else:
            st.error("Please enter some code to analyze.")

    # Display results if available
    if 'analysis_results' in st.session_state:
        st.markdown("---")
        display_analysis_results()


def perform_code_analysis(code, num_runs=5):
    """Perform comprehensive code analysis."""
    
    results = {
        "code_metrics": analyze_code_structure(code),
        "performance_analysis": analyze_performance(code, num_runs),
        "carbon_emissions": calculate_carbon_emissions(code, num_runs),
        "optimization_suggestions": generate_optimization_suggestions(code),
        "problems_detected": detect_code_problems(code)
    }
    
    return results

def analyze_code_structure(code):
    """Analyze the structure of the code."""
    try:
        tree = ast.parse(code)
        
        metrics = {
            "lines_of_code": len(code.split('\n')),
            "functions": len([node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]),
            "classes": len([node for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]),
            "loops": len([node for node in ast.walk(tree) if isinstance(node, (ast.For, ast.While))]),
            "nested_loops": count_nested_loops(tree),
            "recursive_calls": count_recursive_calls(tree),
            "imports": len([node for node in ast.walk(tree) if isinstance(node, ast.Import)])
        }
        
        return metrics
    except SyntaxError:
        return {"error": "Invalid Python syntax"}

def count_nested_loops(tree):
    """Count nested loop structures accurately."""
    nested_pairs = set()
    
    def check_nested_loops(node, parent_loop=None):
        """Recursively check for nested loops."""
        if isinstance(node, (ast.For, ast.While)):
            if parent_loop is not None:
                # Found a nested loop
                nested_pairs.add((parent_loop, node))
            # Check children with this loop as parent
            for child in ast.iter_child_nodes(node):
                check_nested_loops(child, node)
        else:
            # Continue checking children with same parent
            for child in ast.iter_child_nodes(node):
                check_nested_loops(child, parent_loop)
    
    check_nested_loops(tree)
    return len(nested_pairs)

def count_recursive_calls(tree):
    """Count recursive function calls."""
    recursive_count = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            for child in ast.walk(node):
                if isinstance(child, ast.Call) and isinstance(child.func, ast.Name):
                    if child.func.id == node.name:
                        recursive_count += 1
    return recursive_count

def analyze_performance(code, num_runs=5):
    """Analyze code performance by running it multiple times for consistency."""
    try:
        # Create a temporary file to run the code
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            f.write(code)
            temp_file = f.name
        
        # Warm-up run to stabilize system (not counted in results)
        try:
            subprocess.run([sys.executable, temp_file], 
                          capture_output=True, text=True, timeout=10)
            time.sleep(0.2)  # Let system stabilize after warm-up
        except:
            pass  # Ignore warm-up errors
        
        # Run multiple times for consistent results (user-selected number of runs)
        execution_times = []
        memory_usages = []
        outputs = []
        errors = []
        
        for run in range(num_runs):
            try:
                # Create a fresh subprocess for more accurate measurement
                # Measure execution time and resource usage
                start_time = time.perf_counter()  # More precise timing
                
                # Start the subprocess and monitor it
                process = subprocess.Popen([sys.executable, temp_file], 
                                         stdout=subprocess.PIPE,
                                         stderr=subprocess.PIPE,
                                         text=True)
                
                # Monitor memory usage during execution
                max_memory = 0
                measurements = []
                
                try:
                    # Measure immediately after start
                    try:
                        proc = psutil.Process(process.pid)
                        initial_memory = proc.memory_info().rss / (1024 * 1024)  # Convert to MB
                        max_memory = initial_memory
                        measurements.append(initial_memory)
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        pass
                    
                    # Poll the process and measure memory multiple times
                    poll_count = 0
                    while process.poll() is None and poll_count < 1000:  # Limit polling
                        try:
                            proc = psutil.Process(process.pid)
                            mem_info = proc.memory_info()
                            current_memory = mem_info.rss / (1024 * 1024)  # Convert to MB
                            max_memory = max(max_memory, current_memory)
                            measurements.append(current_memory)
                        except (psutil.NoSuchProcess, psutil.AccessDenied):
                            break
                        time.sleep(0.01)  # 10ms polling interval
                        poll_count += 1
                except Exception:
                    pass
                
                # Wait for process to complete and get output
                stdout, stderr = process.communicate(timeout=10)
                result = type('obj', (object,), {'stdout': stdout, 'stderr': stderr, 'returncode': process.returncode})()
                
                end_time = time.perf_counter()
                
                execution_time = end_time - start_time
                execution_times.append(execution_time)
                
                # Try to get final memory measurement if process still exists
                try:
                    if hasattr(process, 'pid') and process.pid:
                        try:
                            proc = psutil.Process(process.pid)
                            final_memory = proc.memory_info().rss / (1024 * 1024)  # Convert to MB
                            max_memory = max(max_memory, final_memory)
                            measurements.append(final_memory)
                        except (psutil.NoSuchProcess, psutil.AccessDenied):
                            pass
                except (AttributeError, ValueError):
                    pass
                
                # Use the maximum memory observed during execution
                # This includes Python interpreter overhead, which is part of the actual memory cost
                if measurements:
                    # Use max from all measurements
                    final_max_memory = max(measurements)
                    memory_usages.append(final_max_memory)
                elif max_memory > 0:
                    # Use max_memory if we have it but no measurements list
                    memory_usages.append(max_memory)
                else:
                    # Fallback estimation if we couldn't measure
                    # This happens if process finishes too quickly or we can't access it
                    output_size_mb = len(result.stdout.encode('utf-8')) / (1024 * 1024)
                    code_size_mb = len(code.encode('utf-8')) / (1024 * 1024)
                    
                    # Estimate based on:
                    # - Base Python process: ~15-20MB
                    # - Code size: code itself takes memory
                    # - Output size: stored in memory
                    # - Execution overhead: longer execution may use more memory
                    estimated_memory = max(1.0, 15.0 + code_size_mb * 3 + output_size_mb * 2 + (execution_time * 1.0))
                    memory_usages.append(estimated_memory)
                
                outputs.append(result.stdout)
                if result.stderr:
                    errors.append(result.stderr)
                
                # Small delay between runs to let system stabilize
                if run < num_runs - 1:
                    time.sleep(0.15)
                    
            except subprocess.TimeoutExpired:
                errors.append("Code execution timed out (exceeded 10 seconds)")
                break
            except Exception as e:
                error_msg = str(e)
                # Clean up error message - remove file paths
                if "/tmp/" in error_msg or "File" in error_msg:
                    # Extract just the error message and line number
                    lines = error_msg.split('\n')
                    cleaned_lines = []
                    for line in lines:
                        if "File" in line and ("/tmp/" in line or "\\tmp\\" in line):
                            # Extract line number if present
                            if "line" in line.lower():
                                import re
                                line_match = re.search(r'line (\d+)', line, re.IGNORECASE)
                                if line_match:
                                    line_num = line_match.group(1)
                                    cleaned_lines.append(f"Line {line_num}:")
                        elif line.strip() and not line.strip().startswith("^"):
                            cleaned_lines.append(line)
                    error_msg = "\n".join(cleaned_lines) if cleaned_lines else str(e)
                errors.append(error_msg)
                break
        
        # Clean up
        os.unlink(temp_file)
        
        if not execution_times:
            return {
                "execution_time": 0,
                "memory_usage": 0,
                "success": False,
                "output": "",
                "error": "; ".join(errors) if errors else "Execution failed"
            }
        
        # Calculate averages and variance
        avg_execution_time = statistics.mean(execution_times)
        avg_memory_usage = statistics.mean(memory_usages)
        
        # Calculate standard deviation for variance indication
        if len(execution_times) > 1:
            std_execution_time = statistics.stdev(execution_times)
            std_memory_usage = statistics.stdev(memory_usages) if len(memory_usages) > 1 else 0
        else:
            std_execution_time = 0
            std_memory_usage = 0
        
        # Calculate coefficient of variation (CV) as percentage
        cv_time = (std_execution_time / avg_execution_time * 100) if avg_execution_time > 0 else 0
        cv_memory = (std_memory_usage / avg_memory_usage * 100) if avg_memory_usage > 0 else 0
        
        # Get the most common output (or first successful one)
        output = outputs[0] if outputs else ""
        
        return {
            "execution_time": avg_execution_time,
            "memory_usage": max(0.01, avg_memory_usage),  # Ensure positive, minimum 0.01 MB
            "success": result.returncode == 0 if execution_times else False,
            "output": output,
            "error": "; ".join(set(errors)) if errors else None,
            "runs": len(execution_times),
            "std_execution_time": std_execution_time,
            "std_memory_usage": std_memory_usage,
            "cv_time": cv_time,  # Coefficient of variation for time
            "cv_memory": cv_memory,  # Coefficient of variation for memory
            "execution_times": execution_times,  # Store raw data
            "memory_usages": memory_usages  # Store raw data
        }
    except Exception as e:
        return {
            "execution_time": 0,
            "memory_usage": 0,
            "success": False,
            "output": "",
            "error": str(e),
            "runs": 0
        }

def calculate_carbon_emissions(code, num_runs=5):
    """Calculate estimated carbon emissions with consistent, positive values."""
    performance = analyze_performance(code, num_runs)
    
    if not performance["success"]:
        return {"error": "Cannot calculate emissions - code execution failed"}
    
    # Get performance metrics (already averaged from multiple runs)
    execution_time = max(0.0001, performance["execution_time"])  # Ensure minimum positive value
    memory_usage = max(0.01, performance["memory_usage"])  # Ensure minimum positive value
    
    # Carbon emission calculation based on:
    # - CPU usage: Average laptop CPU consumes ~15W, with average grid emission factor
    # - Memory usage: RAM consumes ~3W per GB
    # Using standard emission factors: ~0.5 kg CO2 per kWh
    
    # CPU emissions: (power in watts * time in hours) * emission factor
    cpu_power_watts = 15  # Average laptop CPU power
    cpu_energy_kwh = (cpu_power_watts * execution_time / 3600) / 1000  # Convert to kWh
    cpu_emissions = cpu_energy_kwh * 0.5 * 1000  # Convert to grams CO2
    
    # Memory emissions: (power in watts * time in hours) * emission factor
    memory_power_watts = (memory_usage / 1024) * 3  # 3W per GB
    memory_energy_kwh = (memory_power_watts * execution_time / 3600) / 1000  # Convert to kWh
    memory_emissions = memory_energy_kwh * 0.5 * 1000  # Convert to grams CO2
    
    # Ensure all values are positive
    cpu_emissions = max(0.000001, cpu_emissions)
    memory_emissions = max(0.000001, memory_emissions)
    total_emissions = cpu_emissions + memory_emissions
    
    return {
        "total_emissions_grams": total_emissions,
        "cpu_emissions": cpu_emissions,
        "memory_emissions": memory_emissions,
        "execution_time": execution_time,
        "memory_usage_mb": memory_usage
    }

def detect_code_problems(code):
    """Detect common code problems that affect performance with accurate complexity analysis."""
    problems = []
    detected_nested_loops = set()
    detected_recursion = set()
    
    try:
        tree = ast.parse(code)
        
        # Check for nested loops with better complexity analysis
        def analyze_loop_complexity(node, parent_loop=None):
            """Analyze loop complexity."""
            if isinstance(node, (ast.For, ast.While)):
                if parent_loop is not None:
                    # Found nested loop - analyze complexity
                    loop_id = (parent_loop, node)
                    if loop_id not in detected_nested_loops:
                        detected_nested_loops.add(loop_id)
                        
                        # Determine complexity based on loop structure
                        # Simple heuristic: if both loops iterate over same variable or range, likely O(n²)
                        # Otherwise might be O(n*m) or other
                        complexity = "O(n²) or higher"
                        severity = "High"
                        
                        # Check if it's a known inefficient pattern (like bubble sort)
                        if isinstance(node, ast.For) and isinstance(parent_loop, ast.For):
                            # Check if it's a typical O(n²) pattern
                            complexity = "O(n²)"
                            severity = "High"
                        
                        problems.append({
                            "type": "Nested Loops",
                            "severity": severity,
                            "description": f"Nested loops detected - {complexity} complexity",
                            "impact": "Significantly increases execution time and carbon emissions",
                            "complexity": complexity
                        })
                
                # Check children
                for child in ast.iter_child_nodes(node):
                    analyze_loop_complexity(child, node)
            else:
                for child in ast.iter_child_nodes(node):
                    analyze_loop_complexity(child, parent_loop)
        
        analyze_loop_complexity(tree)
        
        # Check for recursive functions without memoization
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                func_name = node.name
                if func_name not in detected_recursion:
                    has_recursion = False
                    for child in ast.walk(node):
                        if isinstance(child, ast.Call) and isinstance(child.func, ast.Name):
                            if child.func.id == func_name:
                                has_recursion = True
                                break
                    
                    if has_recursion:
                        detected_recursion.add(func_name)
                        # Check if memoization is used
                        has_memoization = False
                        for decorator in node.decorator_list:
                            if isinstance(decorator, ast.Name) and 'cache' in decorator.id.lower():
                                has_memoization = True
                                break
                        
                        if not has_memoization:
                            problems.append({
                                "type": "Inefficient Recursion",
                                "severity": "Medium",
                                "description": f"Recursive function '{func_name}' without memoization",
                                "impact": "Can lead to exponential time complexity (O(2^n))"
                            })
        
        # Check for inefficient list operations (only if many appends)
        append_count = code.count('.append(')
        if append_count > 3:
            problems.append({
                "type": "Inefficient List Operations",
                "severity": "Low",
                "description": f"Multiple list append operations ({append_count} found)",
                "impact": "Consider using list comprehension or other optimizations"
            })
        
    except SyntaxError as e:
        error_msg = str(e)
        # Provide helpful hints for common syntax errors
        hint = ""
        if "unexpected EOF" in error_msg or "EOF" in error_msg:
            hint = "💡 Hint: Missing closing parenthesis, bracket, or quote. Check all opening symbols have matching closing symbols."
        elif "invalid syntax" in error_msg.lower():
            hint = "💡 Hint: Check for typos, missing colons (:), or incorrect indentation."
        elif "expected" in error_msg.lower():
            hint = "💡 Hint: Something is missing. Check the line mentioned in the error."
        
        problems.append({
            "type": "Syntax Error",
            "severity": "Critical",
            "description": f"Invalid Python syntax: {error_msg}",
            "impact": "Code cannot be executed",
            "hint": hint
        })
    
    return problems

def generate_optimization_suggestions(code):
    """Generate optimization suggestions based on code analysis."""
    suggestions = []
    problems = detect_code_problems(code)
    
    for problem in problems:
        if problem["type"] == "Nested Loops":
            suggestions.append({
                "problem": "Nested Loops",
                "suggestion": "Consider using built-in functions like sorted(), or vectorized operations with NumPy",
                "example": "Instead of bubble sort, use: sorted(arr) or arr.sort()",
                "carbon_reduction": "50-90%"
            })
        
        elif problem["type"] == "Inefficient Recursion":
            suggestions.append({
                "problem": "Inefficient Recursion",
                "suggestion": "Add memoization or convert to iterative approach",
                "example": "Use @functools.lru_cache or implement with loops",
                "carbon_reduction": "60-95%"
            })
        
        elif problem["type"] == "Inefficient List Operations":
            suggestions.append({
                "problem": "Inefficient List Operations",
                "suggestion": "Use list comprehensions or generator expressions",
                "example": "result = [x*2 for x in data] instead of multiple appends",
                "carbon_reduction": "20-40%"
            })
    
    # Add general suggestions
    if not suggestions:
        suggestions.append({
            "problem": "Code looks efficient",
            "suggestion": "Your code appears to be well-optimized!",
            "example": "Consider profiling with larger datasets to identify bottlenecks",
            "carbon_reduction": "0%"
        })
    
    return suggestions

def display_analysis_results():
    """Display the analysis results in a clean format."""
    results = st.session_state.analysis_results
    
    # Carbon Emissions Summary
    st.subheader("🌍 Carbon Emissions")
    if "carbon_emissions" in results and "error" not in results["carbon_emissions"]:
        emissions = results["carbon_emissions"]
        perf = results.get("performance_analysis", {})
        runs = perf.get("runs", 1)
        cv_time = perf.get("cv_time", 0)
        cv_memory = perf.get("cv_memory", 0)
        std_time = perf.get("std_execution_time", 0)
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total CO₂ Emissions", f"{emissions['total_emissions_grams']:.6f} g")
        with col2:
            time_str = f"{emissions['execution_time']:.6f} s"
            if std_time > 0:
                time_str += f" ±{std_time:.6f}"
            st.metric("Execution Time", time_str)
        with col3:
            st.metric("Memory Usage", f"{emissions['memory_usage_mb']:.2f} MB")
        with col4:
            st.metric("Averaged Over", f"{runs} runs")
        
        # Show variance information
        if runs > 1:
            with st.expander("📊 Variability Information"):
                st.write("**Why do results vary slightly?**")
                st.write("""
                Even with averaging, small variations are normal due to:
                - **System load**: Background processes affect CPU availability
                - **Memory management**: Python's garbage collector runs at different times
                - **OS scheduling**: Operating system task scheduling introduces micro-variations
                - **Cache effects**: First run may be slower due to cache warming
                """)
                
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**Time Variability:** {cv_time:.2f}%")
                    if cv_time < 5:
                        st.success("✅ Very consistent (excellent)")
                    elif cv_time < 10:
                        st.info("ℹ️ Good consistency")
                    else:
                        st.warning("⚠️ Higher variability - consider more runs")
                
                with col2:
                    st.write(f"**Memory Variability:** {cv_memory:.2f}%")
                    if cv_memory < 10:
                        st.success("✅ Consistent")
                    else:
                        st.info("ℹ️ Normal variation")
                
                # Show raw data if user wants to see it
                if st.checkbox("Show raw run data"):
                    exec_times = perf.get("execution_times", [])
                    mem_usages = perf.get("memory_usages", [])
                    if exec_times:
                        df = pd.DataFrame({
                            "Run": range(1, len(exec_times) + 1),
                            "Execution Time (s)": [f"{t:.6f}" for t in exec_times],
                            "Memory Usage (MB)": [f"{m:.2f}" for m in mem_usages]
                        })
                        st.dataframe(df, use_container_width=True)
        else:
            st.caption("💡 Tip: Use more runs (5-10) for more consistent results")
    else:
        st.error("❌ Could not calculate carbon emissions - code execution failed")
    
    st.markdown("---")
    
    # Problems Detected
    st.subheader("⚠️ Problems Detected")
    if "problems_detected" in results and results["problems_detected"]:
        for i, problem in enumerate(results["problems_detected"]):
            severity_color = {
                "Critical": "🔴",
                "High": "🟠", 
                "Medium": "🟡",
                "Low": "🟢"
            }
            
            with st.expander(f"{severity_color.get(problem['severity'], '⚪')} {problem['type']} - {problem['severity']} Severity"):
                st.write(f"**Description:** {problem['description']}")
                if 'complexity' in problem:
                    st.write(f"**Time Complexity:** {problem['complexity']}")
                if 'hint' in problem and problem['hint']:
                    st.info(problem['hint'])
                st.write(f"**Impact:** {problem['impact']}")
    else:
        st.success("✅ No major problems detected!")
    
    st.markdown("---")
    
    # Optimization Suggestions
    st.subheader("💡 Optimization Suggestions")
    if "optimization_suggestions" in results:
        for i, suggestion in enumerate(results["optimization_suggestions"]):
            with st.expander(f"🔧 {suggestion['problem']}"):
                st.write(f"**Suggestion:** {suggestion['suggestion']}")
                if suggestion['example']:
                    st.code(suggestion['example'], language='python')
                st.write(f"**Potential Carbon Reduction:** {suggestion['carbon_reduction']}")
    
    st.markdown("---")
    
    # Code Metrics
    st.subheader("📊 Code Metrics")
    if "code_metrics" in results and "error" not in results["code_metrics"]:
        metrics = results["code_metrics"]
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Structure:**")
            st.write(f"• Lines of Code: {metrics['lines_of_code']}")
            st.write(f"• Functions: {metrics['functions']}")
            st.write(f"• Classes: {metrics['classes']}")
        
        with col2:
            st.write("**Complexity:**")
            st.write(f"• Loops: {metrics['loops']}")
            st.write(f"• Nested Loops: {metrics['nested_loops']}")
            st.write(f"• Recursive Calls: {metrics['recursive_calls']}")
    
    # Performance Results
    if "performance_analysis" in results:
        perf = results["performance_analysis"]
        if perf["success"]:
            st.markdown("---")
            st.subheader("📈 Performance Results")
            if perf["output"]:
                st.write("**Output:**")
                st.code(perf["output"])
        else:
            st.markdown("---")
            st.subheader("❌ Execution Error")
            error_msg = perf.get('error', 'Unknown error')
            st.error(f"**Error:** {error_msg}")
            
            # Provide helpful hints for common errors
            if "SyntaxError" in error_msg or "syntax" in error_msg.lower():
                if "unexpected EOF" in error_msg or "EOF" in error_msg:
                    st.info("💡 **Hint:** You're missing a closing parenthesis `)`, bracket `]`, or quote. Check line 8 - your `print` statement is missing a closing parenthesis!")
                elif "invalid syntax" in error_msg.lower():
                    st.info("💡 **Hint:** Check for typos, missing colons `:`, or incorrect indentation.")
                else:
                    st.info("💡 **Hint:** There's a syntax error in your code. Check the line number mentioned in the error.")
            elif "NameError" in error_msg:
                st.info("💡 **Hint:** A variable or function name is not defined. Check for typos.")
            elif "IndentationError" in error_msg:
                st.info("💡 **Hint:** Python uses indentation to define code blocks. Make sure your indentation is consistent (use spaces or tabs, not both).")

if __name__ == "__main__":
    main()
