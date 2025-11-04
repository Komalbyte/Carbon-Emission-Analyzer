# 🌱 Carbon Emission Analyzer for Code

A revolutionary tool that helps developers understand the environmental impact of their code and provides actionable recommendations to make it more eco-friendly.

## 🎯 Project Vision

Software today is optimized for speed, cost, and user experience, but rarely for environmental sustainability. Every line of code consumes electricity when executed, which indirectly leads to CO₂ emissions. This tool solves this problem by providing developers with an easy-to-use platform that shows the carbon footprint of their code and suggests improvements.

## ✨ Features

- **Carbon Emission Measurement**: Calculate CO₂ emissions based on CPU usage, memory consumption, and execution time
- **Performance Analysis**: Measure runtime, CPU, and memory usage with multiple runs for accuracy
- **User-Configurable Averaging**: Choose how many times to run your code (1-20 runs) for consistent results
- **Variance Analysis**: See why results vary and understand the consistency of measurements
- **Code Optimization Detection**: Identify inefficient patterns and suggest better alternatives
- **Time Complexity Analysis**: Accurate detection of nested loops and their complexity (O(n²), O(n*m), etc.)
- **Clean Interface**: Minimalist, single-page interface focused on results
- **Real-time Analysis**: Instant feedback on code performance and carbon footprint

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd "Carbon Emission Analyzer"
   ```

2. **Create a virtual environment (recommended)**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Application**:
   ```bash
   streamlit run app.py
   ```

5. **Open your browser** and navigate to `http://localhost:8501`

## 📖 How to Use

### Step 1: Configure Analysis Settings
- Open the sidebar (⚙️ Configuration)
- Select the number of runs for averaging (1-20)
  - **1 run**: Fast but less accurate
  - **5 runs**: Recommended for balanced accuracy and speed
  - **10-20 runs**: Most accurate but slower

### Step 2: Enter Your Code
- Paste your Python code into the text area, OR
- Upload a Python file (.py) using the file uploader

### Step 3: Analyze
- Click the "🚀 Analyze Code" button
- Wait for analysis to complete (shows progress with number of runs)

### Step 4: Review Results
The app displays:
- **🌍 Carbon Emissions**: Total CO₂ emissions in grams, execution time, and memory usage
- **⚠️ Problems Detected**: Issues found in your code with severity levels
- **💡 Optimization Suggestions**: How to fix problems and reduce carbon emissions
- **📊 Code Metrics**: Statistics about your code structure

## 🔍 Understanding the Results

### Carbon Emissions
- **Total CO₂ Emissions**: Estimated carbon footprint in grams
- **Execution Time**: Average time with standard deviation (±)
- **Memory Usage**: Average memory consumption in MB
- **Averaged Over**: Number of runs used for calculation

### Variability Information
Click on "📊 Variability Information" to understand why results vary:

**Why do results vary slightly?**
Even with averaging, small variations are normal due to:
- **System load**: Background processes affect CPU availability
- **Memory management**: Python's garbage collector runs at different times
- **OS scheduling**: Operating system task scheduling introduces micro-variations
- **Cache effects**: First run may be slower due to cache warming

**Understanding Variability Metrics:**
- **Time Variability (CV)**: Coefficient of Variation percentage
  - < 5%: ✅ Very consistent (excellent)
  - 5-10%: ℹ️ Good consistency
  - > 10%: ⚠️ Higher variability - consider more runs
- **Memory Variability**: Similar metrics for memory usage

**View Raw Data**: Check the "Show raw run data" checkbox to see individual run measurements

### Problems Detected
- **🔴 Critical**: Syntax errors or code that cannot execute
- **🟠 High**: Nested loops with O(n²) complexity, major performance issues
- **🟡 Medium**: Inefficient recursion without memoization
- **🟢 Low**: Minor optimizations like list operations

Each problem shows:
- **Description**: What was detected
- **Time Complexity**: Algorithm complexity (if applicable)
- **Impact**: How it affects performance and emissions

### Optimization Suggestions
For each problem, you'll see:
- **Suggestion**: How to fix the issue
- **Example Code**: Optimized code example
- **Potential Carbon Reduction**: Estimated percentage reduction

## 🛠️ How It Works

### 1. Code Analysis
- **AST Parsing**: Analyzes code structure using Python's Abstract Syntax Tree
- **Pattern Detection**: Identifies inefficient algorithms, nested loops, recursion
- **Complexity Analysis**: Determines time complexity (O(n²), O(n log n), etc.)

### 2. Performance Measurement
- **Multiple Runs**: Executes code multiple times (user-configurable)
- **Warm-up Run**: Performs one warm-up run to stabilize the system
- **Precise Timing**: Uses `time.perf_counter()` for high-precision measurements
- **Averaging**: Calculates mean, standard deviation, and coefficient of variation

### 3. Carbon Emission Calculation
Based on standard emission factors:
- **CPU Power**: ~15W average laptop CPU consumption
- **Memory Power**: ~3W per GB of RAM
- **Emission Factor**: 0.5 kg CO₂ per kWh (average grid emission factor)
- **Formula**: (Power × Time) × Emission Factor = CO₂ Emissions

### 4. Problem Detection
- **Nested Loops**: Detects and analyzes complexity (not all are O(n²))
- **Recursion**: Identifies recursive functions without memoization
- **Inefficient Operations**: Flags multiple list appends, etc.

### 5. Optimization Suggestions
- **Algorithm Alternatives**: Suggests better algorithms (e.g., sorted() vs bubble sort)
- **Code Patterns**: Recommends list comprehensions, memoization, etc.
- **Carbon Impact**: Estimates potential emission reductions

## 📊 Example Use Cases

### Example 1: Bubble Sort (Inefficient)
```python
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

arr = [64, 34, 25, 12, 22, 11, 90]
sorted_arr = bubble_sort(arr)
print("Sorted array:", sorted_arr)
```

**Results:**
- ⚠️ **Problem**: Nested Loops - O(n²) complexity
- 💡 **Suggestion**: Use `sorted(arr)` instead
- 📉 **Carbon Reduction**: 50-90% reduction possible

### Example 2: Optimized Version
```python
arr = [64, 34, 25, 12, 22, 11, 90]
sorted_arr = sorted(arr)  # Much more efficient!
print("Sorted array:", sorted_arr)
```

**Results:**
- ✅ **No major problems detected**
- 📉 **Lower carbon emissions** (50-70% reduction)
- ⚡ **Faster execution** (5-10x faster)

### Example 3: Recursive Fibonacci (Inefficient)
```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

result = fibonacci(35)
print(f"Fibonacci(35) = {result}")
```

**Results:**
- ⚠️ **Problem**: Inefficient Recursion - O(2^n) complexity
- 💡 **Suggestion**: Add memoization or use iterative approach
- 📉 **Carbon Reduction**: 60-95% reduction possible

## ⚙️ Configuration Options

### Number of Runs
- **Location**: Sidebar → "Number of runs for averaging"
- **Range**: 1-20 runs
- **Default**: 5 runs
- **Recommendation**:
  - Quick test: 1-3 runs
  - Normal use: 5-10 runs
  - Accurate analysis: 10-20 runs

**Note**: More runs = more accurate but slower. The app performs a warm-up run before measurements to ensure consistency.

## 🔧 Technical Details

### Performance Measurement
- Uses `subprocess` to run code in isolated environment
- Measures execution time with `time.perf_counter()` (microsecond precision)
- Estimates memory usage based on output size and execution patterns
- Calculates statistical metrics: mean, standard deviation, coefficient of variation

### Carbon Calculation Formula
```
CPU Energy (kWh) = (CPU Power (W) × Execution Time (s)) / 3,600,000
Memory Energy (kWh) = (Memory Power (W) × Execution Time (s)) / 3,600,000
Total CO₂ (g) = (CPU Energy + Memory Energy) × Emission Factor (0.5 kg/kWh) × 1000
```

### Code Analysis
- **AST Parsing**: Uses Python's `ast` module for code structure analysis
- **Complexity Detection**: Analyzes loop nesting to determine actual complexity
- **Pattern Matching**: Identifies common inefficient patterns

## 🏗️ Architecture

```
Frontend (Streamlit) ←→ Backend (Python)
    ↓
Code Analysis Engine (AST Parsing)
    ↓
Performance Profiler (Multiple Runs + Averaging)
    ↓
Emission Calculator (Energy-based Calculation)
    ↓
Optimization Detector (Pattern Analysis)
    ↓
Results Display (Metrics + Suggestions)
```

## 🔧 Technical Stack

- **Frontend**: Streamlit (Python-based web framework)
- **Backend**: Python 3.8+
- **Performance Monitoring**: psutil, time.perf_counter
- **Code Analysis**: AST parsing (built-in)
- **Statistics**: statistics module (built-in)
- **Data Handling**: pandas, subprocess

## 📁 Project Structure

```
Carbon Emission Analyzer/
├── app.py                 # Main Streamlit application
├── core/                  # Core analysis modules
│   ├── analyzer.py        # Code analysis engine
│   ├── profiler.py        # Performance profiling
│   ├── emissions.py       # Carbon emission calculations
│   └── optimizer.py       # Code optimization suggestions
├── utils/                 # Utility modules
│   ├── code_runner.py     # Safe code execution
│   └── report_generator.py # Report generation
├── data/                  # Data files
│   └── emission_factors.json # Emission data
├── tests/                 # Test suite
├── requirements.txt       # Dependencies
├── README.md             # This file
└── .venv/                # Virtual environment (created during setup)
```

## ❓ Frequently Asked Questions

### Q: Why do results vary when I run the same code multiple times?
**A**: Small variations are normal and expected. The app shows variance metrics to explain this:
- System load from background processes
- Python's garbage collector timing
- OS task scheduling
- Cache effects

The app averages multiple runs to minimize these variations. Check the "Variability Information" section for detailed metrics.

### Q: How many runs should I use?
**A**: 
- **1-3 runs**: Quick testing
- **5 runs**: Recommended for most use cases (default)
- **10-20 runs**: For publication or detailed analysis

### Q: Why are carbon emissions so small?
**A**: The emissions are measured in grams of CO₂. For small code snippets, emissions are indeed very small (micrograms to milligrams). This is accurate - individual code executions have minimal impact, but the tool helps identify patterns that scale poorly.

### Q: Can I analyze code with external dependencies?
**A**: The code runs in a subprocess with the same Python environment. If your code requires external packages, make sure they're installed in your virtual environment.

### Q: What if my code has syntax errors?
**A**: The app will detect syntax errors and show them as "Critical" problems. Fix the syntax errors before analyzing.

### Q: How accurate are the carbon emissions?
**A**: The calculations use standard emission factors and average power consumption values. They provide reasonable estimates for comparison purposes. Actual emissions depend on:
- Your hardware specifications
- Regional electricity grid emission factors
- System load at execution time

## 🧪 Testing

Run the test suite:
```bash
pytest tests/
```

Or use the provided test runner:
```bash
python run_tests.py
```

## 🐛 Troubleshooting

### App won't start
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version: `python --version` (needs 3.8+)
- Activate virtual environment if using one

### Results seem inconsistent
- Increase the number of runs (try 10-20)
- Close other applications to reduce system load
- Check the "Variability Information" section to see CV metrics

### Code execution fails
- Check for syntax errors in your code
- Make sure all required imports are available
- Check the error message in the results

### Memory usage shows negative or zero
- This shouldn't happen with the current implementation
- If it does, try increasing the number of runs

## 📈 Future Enhancements

- **Multi-language Support**: C++, Java, JavaScript
- **GitHub Integration**: Analyze carbon impact of commits
- **Historical Tracking**: Track emissions over time
- **Team Analytics**: Track team-wide carbon footprint
- **CI/CD Integration**: Automated emission tracking
- **Hardware Profiling**: Detect and use actual hardware specs

## 🤝 Contributing

This is an academic project demonstrating sustainable software development practices. Contributions are welcome!

## 📚 Research & Methodology

The tool uses established methodologies for:
- **Carbon Footprint Calculation**: Based on energy consumption and standard emission factors (0.5 kg CO₂/kWh)
- **Performance Profiling**: Industry-standard tools for accurate measurements
- **Code Analysis**: AST-based pattern detection for reliable optimization suggestions
- **Statistical Analysis**: Mean, standard deviation, and coefficient of variation for variance understanding

## 🎓 Academic Value

This project demonstrates:
- **Environmental Awareness**: Understanding software's carbon impact
- **Performance Optimization**: Practical application of algorithm efficiency
- **Software Engineering**: Full-stack development with real-world impact
- **Data Visualization**: Effective communication of complex metrics
- **Sustainability**: Green computing principles in practice
- **Statistical Analysis**: Understanding variance and consistency in measurements

## 📄 License

This project is created for academic purposes and demonstration of sustainable software development practices.

---

## 🎯 Quick Reference

### For Your Presentation

**Key Points to Mention:**
1. "This tool helps developers write eco-friendly code by showing carbon emissions"
2. "It detects inefficient algorithms that waste energy"
3. "Shows exact carbon emissions in grams with variance analysis"
4. "Provides specific optimization suggestions with code examples"
5. "Uses multiple runs and averaging for consistent, accurate results"
6. "Explains why results vary slightly (system load, OS scheduling, etc.)"

**Demo Flow:**
1. Show inefficient code (bubble sort) → High emissions, problems detected
2. Show optimized code (sorted()) → Lower emissions, no problems
3. Explain variance metrics → Show consistency indicators
4. Show optimization suggestions → Demonstrate actionable recommendations

**Built with ❤️ for a greener future of software development**
