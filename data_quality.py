import pandas as pd

files = [
    "departments.csv",
    "employees.csv",
    "attendance.csv",
    "performance.csv",
    "salary_history.csv"
]

for file in files:

    print("\n==============================")
    print("FILE:", file)
    print("==============================")

    df = pd.read_csv(file)

    print("Columns:", df.columns.tolist())

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:", df.duplicated().sum())

    print("\nTotal rows:", len(df))