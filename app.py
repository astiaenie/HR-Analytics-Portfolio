
import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

# PAGE CONFIGURATION
st.set_page_config(
    page_title="HR Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# DATABASE CONNECTION
# DATABASE CONNECTION
load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

engine = create_engine(
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)
# LOAD DATABASE
@st.cache_data
def load_data():
    employees = pd.read_sql("SELECT * FROM employees", engine)
    attendance = pd.read_sql("SELECT * FROM attendance", engine)
    performance = pd.read_sql("SELECT * FROM performance", engine)
    salary = pd.read_sql("SELECT * FROM salary_history", engine)
    departments = pd.read_sql("SELECT * FROM departments", engine)

    return employees, attendance, performance, salary, departments


employees, attendance, performance, salary, departments = load_data()

# CUSTOM DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #F4F7FB;
}

[data-testid="stSidebar"] {
    background-color: #10243A;
}

[data-testid="stSidebar"] * {
    color: white;
}

.main-title {
    font-size: 34px;
    font-weight: 750;
    color: #142D4E;
    margin-bottom: 0;
}

.subtitle {
    color: #718096;
    font-size: 15px;
    margin-top: 5px;
}

.section-title {
    color: #142D4E;
    font-size: 21px;
    font-weight: 700;
    margin-top: 12px;
    margin-bottom: 12px;
}

[data-testid="stMain"] .stMarkdown p,
[data-testid="stMain"] .stMarkdown li,
[data-testid="stMain"] .stMarkdown strong {
    color: #334155 !important;
}

[data-testid="stMain"] .stMarkdown {
    color: #334155 !important;
}


div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E3EAF2;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(20, 45, 78, 0.04);
}

div[data-testid="stMetricLabel"] {
    color: #64748B;
    font-weight: 600;
}

div[data-testid="stMetricValue"] {
    color: #142D4E;
    font-weight: 750;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #E3EAF2;
    border-radius: 10px;
}

hr {
    border-color: #E1E8F0;
}
</style>
""", unsafe_allow_html=True)

# DASHBOARD HEADER
st.markdown(
    '<p class="main-title">Human Resources Analytics</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Workforce Intelligence | Employee Performance | Compensation Insights</p>',
    unsafe_allow_html=True
)

st.write("")

# DEPARTMENT FILTER
st.sidebar.title("HR Analytics")
st.sidebar.caption("WORKFORCE DASHBOARD")
st.sidebar.divider()
st.sidebar.subheader("Dashboard Filters")

department_lookup = departments.set_index("dept_id")["dept_name"].to_dict()

employees = employees.copy()
employees["dept_name"] = employees["dept_id"].map(department_lookup)

department_options = sorted(
    employees["dept_name"].dropna().unique()
)

selected_department = st.sidebar.selectbox(
    "Select Department",
    ["All"] + department_options
)

filtered_employees = employees.copy()

if selected_department != "All":
    filtered_employees = filtered_employees[
        filtered_employees["dept_name"] == selected_department
    ]

employee_ids = filtered_employees["emp_id"].tolist()

filtered_performance = performance[
    performance["emp_id"].isin(employee_ids)
]

filtered_salary = salary[
    salary["emp_id"].isin(employee_ids)
]

filtered_attendance = attendance[
    attendance["emp_id"].isin(employee_ids)
]

st.sidebar.divider()
st.sidebar.caption("Data Source: PostgreSQL")
st.sidebar.caption("Dashboard: Streamlit + Plotly")

# WORKFORCE OVERVIEW
st.markdown(
    '<p class="section-title">Workforce Overview</p>',
    unsafe_allow_html=True
)

total_employees = len(filtered_employees)

active_employees = (
    filtered_employees["status"] == "active"
).sum()

active_rate = (
    active_employees / total_employees * 100
    if total_employees > 0 else 0
)

average_performance = filtered_performance["overall_score"].mean()
average_salary = filtered_salary["total_idr"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Employees",
    f"{total_employees:,}"
)

col2.metric(
    "Active Employees",
    f"{active_employees:,}",
    f"{active_rate:.1f}% active"
)

col3.metric(
    "Average Performance",
    f"{average_performance:.2f}"
    if pd.notna(average_performance) else "N/A"
)

col4.metric(
    "Average Recorded Salary",
    f"Rp {average_salary / 1_000_000:.1f}M"
    if pd.notna(average_salary) else "N/A"
)

st.divider()

# HR INSIGHTS
st.markdown(
    '<p class="section-title">HR Insights</p>',
    unsafe_allow_html=True
)

resigned_employees = (
    filtered_employees["status"] == "resigned"
).sum()

resignation_rate = (
    resigned_employees / total_employees * 100
    if total_employees > 0 else 0
)

total_attendance = len(filtered_attendance)

present_rate = (
    (filtered_attendance["status"] == "present").sum()
    / total_attendance * 100
    if total_attendance > 0 else 0
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Resignation Rate", f"{resignation_rate:.1f}%")
col2.metric("Present Rate", f"{present_rate:.1f}%")

col3.metric(
    "Average Performance",
    f"{average_performance:.2f}"
    if pd.notna(average_performance) else "N/A"
)

col4.metric("Resigned Employees", f"{resigned_employees:,}")

st.divider()

# EMPLOYEE STATUS AND ATTENDANCE
left, right = st.columns(2)

with left:
    st.markdown(
        '<p class="section-title">Employee Status</p>',
        unsafe_allow_html=True
    )

    status_data = (
        filtered_employees.groupby("status")
        .size()
        .reset_index(name="employees")
    )

    if not status_data.empty:
        fig_status = px.pie(
            status_data,
            names="status",
            values="employees",
            hole=0.55,
            color_discrete_sequence=px.colors.qualitative.Bold
        )

        fig_status.update_traces(
            textposition="inside",
            textinfo="percent+label",
            hovertemplate="%{label}<br>Employees: %{value}<extra></extra>"
        )

        fig_status.update_layout(
            height=350,
            margin=dict(t=20, b=20, l=20, r=20),
            legend_title_text="Employee Status"
        )

        st.plotly_chart(fig_status, width="stretch")

    else:
        st.info("No employee data available.")

with right:
    st.markdown(
        '<p class="section-title">Attendance Analysis</p>',
        unsafe_allow_html=True
    )

    attendance_data = (
        filtered_attendance.groupby("status")
        .size()
        .reset_index(name="records")
    )

    if not attendance_data.empty:
        fig_attendance = px.bar(
            attendance_data,
            x="status",
            y="records",
            color="status",
            text="records",
            color_discrete_sequence=px.colors.qualitative.Bold
        )

        fig_attendance.update_traces(
            textposition="outside"
        )

        fig_attendance.update_layout(
            height=350,
            xaxis_title="Attendance Status",
            yaxis_title="Number of Records",
            showlegend=False,
            margin=dict(t=20, b=20, l=20, r=20)
        )

        st.plotly_chart(fig_attendance, width="stretch")

    else:
        st.info("No attendance data available.")

st.divider()

# EMPLOYEE PERFORMANCE
st.markdown(
    '<p class="section-title">Employee Performance</p>',
    unsafe_allow_html=True
)

if not filtered_performance.empty:

    performance_data = (
        filtered_performance[
            ["overall_score", "kpi_score", "attitude_score"]
        ].mean()
        .reset_index()
    )

    performance_data.columns = ["Metric", "Average Score"]

    performance_data["Metric"] = performance_data["Metric"].replace({
        "overall_score": "Overall Score",
        "kpi_score": "KPI Score",
        "attitude_score": "Attitude Score"
    })

    fig_performance = px.bar(
        performance_data,
        x="Metric",
        y="Average Score",
        color="Metric",
        text_auto=".2f",
        color_discrete_sequence=px.colors.qualitative.Vivid
    )

    fig_performance.update_traces(
        textposition="outside"
    )

    fig_performance.update_layout(
        height=380,
        yaxis_title="Average Rating",
        xaxis_title="Performance Metric",
        yaxis=dict(range=[0, 5]),
        showlegend=False,
        margin=dict(t=25, b=20, l=20, r=20)
    )

    st.plotly_chart(fig_performance, width="stretch")

else:
    st.info("No performance data available.")

st.divider()

# SALARY ANALYSIS
st.markdown(
    '<p class="section-title">Salary Analysis</p>',
    unsafe_allow_html=True
)

if not filtered_salary.empty:

    salary_data = filtered_salary.copy()

    salary_data["salary_million"] = (
        salary_data["total_idr"] / 1_000_000
    )

    fig_salary = px.histogram(
        salary_data,
        x="salary_million",
        nbins=25,
        color_discrete_sequence=["#4169A1"]
    )

    fig_salary.update_layout(
        height=380,
        xaxis_title="Total Salary (Million IDR)",
        yaxis_title="Number of Salary Records",
        margin=dict(t=25, b=20, l=20, r=20)
    )

    st.plotly_chart(fig_salary, width="stretch")

else:
    st.info("No salary data available.")

st.divider()

# EMPLOYEE DATA
st.markdown(
    '<p class="section-title">Employee Data</p>',
    unsafe_allow_html=True
)

st.caption(
    f"Showing {len(filtered_employees):,} employees"
)

st.dataframe(
    filtered_employees,
    width="stretch",
    hide_index=True
)

csv_data = filtered_employees.to_csv(
    index=False
).encode("utf-8-sig")

st.download_button(
    label="Download Employee Data (CSV)",
    data=csv_data,
    file_name="employee_data.csv",
    mime="text/csv"
)


st.divider()

# KEY FINDINGS
st.markdown(
    '<p class="section-title">Key Findings</p>',
    unsafe_allow_html=True
)

total_records = len(employees)

resigned_count = (
    employees["status"] == "resigned"
).sum()

active_count = (
    employees["status"] == "active"
).sum()

overall_turnover = (
    resigned_count / total_records * 100
    if total_records > 0 else 0
)

overall_active = (
    active_count / total_records * 100
    if total_records > 0 else 0
)

overall_performance = performance["overall_score"].mean()
average_work_hours = attendance["work_hours"].mean()

st.markdown(
    f"""
    **Overall Dataset Findings**

    - **Workforce:** {overall_active:.1f}% of employees are currently active.
    - **Resignation:** {overall_turnover:.1f}% of employees have resigned.
    - **Performance:** Average overall performance score is {overall_performance:.2f}.
    - **Attendance:** Average recorded work hours are {average_work_hours:.2f} hours.
    """
)

# FOOTER
st.divider()

st.caption(
    "HR Analytics Portfolio Project | Python | PostgreSQL | Streamlit | Plotly"
)
