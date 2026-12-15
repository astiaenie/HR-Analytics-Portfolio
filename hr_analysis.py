
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine
from pathlib import Path

# DATABASE CONNECTION
engine = create_engine(
    "postgresql+psycopg2://postgres:SmartSeating123!@localhost:1234/hr_analytics"
)

# OUTPUT FOLDER
output_dir = Path("outputs")
output_dir.mkdir(exist_ok=True)

# LOAD DATA
employees = pd.read_sql("SELECT * FROM employees", engine)
departments = pd.read_sql("SELECT * FROM departments", engine)
attendance = pd.read_sql("SELECT * FROM attendance", engine)
performance = pd.read_sql("SELECT * FROM performance", engine)
salary = pd.read_sql("SELECT * FROM salary_history", engine)

# DATA VALIDATION
datasets = {
    "employees": employees,
    "departments": departments,
    "attendance": attendance,
    "performance": performance,
    "salary_history": salary
}

print("\nHR ANALYTICS DATA VALIDATION")

for name, df in datasets.items():
    print(f"\n{name.upper()}")
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Missing values:", df.isnull().sum().sum())
    print("Duplicate rows:", df.duplicated().sum())

# EMPLOYEE STATUS ANALYSIS
status_analysis = (
    employees.groupby("status")
    .size()
    .reset_index(name="total_employees")
)

status_analysis["percentage"] = (
    status_analysis["total_employees"]
    / len(employees) * 100
)

status_analysis.to_csv(
    output_dir / "employee_status_analysis.csv",
    index=False
)

# ATTENDANCE ANALYSIS
attendance_analysis = (
    attendance.groupby("status")
    .size()
    .reset_index(name="total_records")
)

attendance_analysis["percentage"] = (
    attendance_analysis["total_records"]
    / len(attendance) * 100
)

attendance_analysis.to_csv(
    output_dir / "attendance_analysis.csv",
    index=False
)

# PERFORMANCE ANALYSIS
performance_analysis = performance[
    ["overall_score", "kpi_score", "attitude_score"]
].mean().reset_index()

performance_analysis.columns = ["metric", "average_score"]

performance_analysis.to_csv(
    output_dir / "performance_analysis.csv",
    index=False
)

# SALARY ANALYSIS
salary_summary = salary[
    ["base_salary_idr", "allowances_idr", "total_idr"]
].agg(["mean", "min", "max"]).round(0)

salary_summary.to_csv(
    output_dir / "salary_summary.csv"
)

# VISUALIZATION STYLE
sns.set_theme(style="whitegrid", palette="viridis")

# CHART 1: EMPLOYEE STATUS
plt.figure(figsize=(9, 6))
sns.barplot(
    data=status_analysis,
    x="status",
    y="total_employees"
)
plt.title("Employee Workforce Distribution", fontsize=16)
plt.xlabel("Employment Status")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.savefig(output_dir / "employee_status.png", dpi=300)
plt.close()

# CHART 2: ATTENDANCE STATUS
plt.figure(figsize=(9, 6))
sns.barplot(
    data=attendance_analysis,
    x="status",
    y="total_records"
)
plt.title("Employee Attendance Distribution", fontsize=16)
plt.xlabel("Attendance Status")
plt.ylabel("Attendance Records")
plt.tight_layout()
plt.savefig(output_dir / "attendance_distribution.png", dpi=300)
plt.close()

# CHART 3: PERFORMANCE METRICS
plt.figure(figsize=(9, 6))
sns.barplot(
    data=performance_analysis,
    x="metric",
    y="average_score"
)
plt.title("Average Employee Performance Scores", fontsize=16)
plt.xlabel("Performance Metrics")
plt.ylabel("Average Score")
plt.tight_layout()
plt.savefig(output_dir / "performance_metrics.png", dpi=300)
plt.close()

# CHART 4: SALARY DISTRIBUTION
plt.figure(figsize=(9, 6))
sns.histplot(
    data=salary,
    x="total_idr",
    bins=25,
    kde=True
)
plt.title("Employee Salary Distribution", fontsize=16)
plt.xlabel("Total Salary (IDR)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(output_dir / "salary_distribution.png", dpi=300)
plt.close()

print("\nHR ANALYTICS PYTHON ANALYSIS COMPLETED!")
print("All reports and charts saved in the outputs folder.")
