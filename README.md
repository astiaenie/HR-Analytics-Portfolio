# HR Analytics Dashboard

An interactive Human Resources Analytics Dashboard built using Python, PostgreSQL, Streamlit, and Plotly to analyze workforce data and support data-driven HR decisions.

## Project Overview

This project analyzes employee information, attendance records, performance evaluations, and salary history. The dashboard presents key workforce metrics and visual insights through interactive charts and department filters.

## Technologies Used

- **Python** – Data processing and analysis
- **Pandas** – Data manipulation
- **PostgreSQL** – Database management and SQL analysis
- **SQLAlchemy** – Database connectivity
- **Streamlit** – Interactive dashboard development
- **Plotly** – Data visualization

## Dataset

The project uses five datasets:

| Dataset | Records |
|---|---:|
| Employees | 500 |
| Departments | 15 |
| Attendance | 3,000 |
| Performance | 600 |
| Salary History | 1,500 |
| **Total** | **5,615** |

## Dashboard Features

- Workforce overview and employee statistics
- Department-based filtering
- Employee status distribution
- Attendance analysis
- Employee performance metrics
- Salary history distribution
- Employee data table
- CSV export functionality
- Key HR findings

## Key Findings

Based on the analyzed dataset:

- 80% of employees are currently active.
- 14% of employees have resigned.
- Average overall performance score is 3.27.
- Average recorded attendance work hours are 9.84 hours.

## Project Structure

```text
hr-analytics/
│
├── app.py
├── import_data.py
├── analysis.sql
├── run_sql.py
├── hr_analysis.py
│
├── departments.csv
├── employees.csv
├── attendance.csv
├── performance.csv
├── salary_history.csv
│
└── outputs/
    ├── employee_status_analysis.csv
    ├── attendance_analysis.csv
    ├── performance_analysis.csv
    ├── salary_summary.csv
    ├── employee_status.png
    ├── attendance_distribution.png
    ├── performance_metrics.png
    └── salary_distribution.png
```

## How to Run

1. Install the required Python libraries.
2. Configure the PostgreSQL database connection.
3. Import the datasets into PostgreSQL.
4. Run the SQL analysis scripts.
5. Start the Streamlit dashboard.

```bash
pip install pandas sqlalchemy psycopg2-binary streamlit plotly matplotlib seaborn
```

Run the dashboard:

```bash
python -m streamlit run app.py
```

## Project Objective

The objective of this project is to develop practical skills in data analytics, SQL querying, database management, Python programming, and interactive dashboard development.

## Author

HR Analytics Portfolio Project