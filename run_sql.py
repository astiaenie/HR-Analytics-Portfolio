
import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path

engine = create_engine(
    "postgresql+psycopg2://postgres:SmartSeating123!@localhost:1234/hr_analytics"
)

query = Path("analysis.sql").read_text(encoding="utf-8")

with engine.connect() as connection:
    result = connection.exec_driver_sql(query)

    for row in result.fetchall():
        print(row)

print("SQL Analysis executed successfully!")
