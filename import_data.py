
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    "postgresql+psycopg2://postgres:SmartSeating123!@localhost:1234/hr_analytics"
)

files = [
    "departments",
    "employees",
    "attendance",
    "performance",
    "salary_history"
]

for name in files:
    df = pd.read_csv(f"{name}.csv")
    df.to_sql(name, engine, if_exists="replace", index=False)
    print(f"{name}: {len(df)} rows loaded")

print("All HR datasets imported successfully!")
