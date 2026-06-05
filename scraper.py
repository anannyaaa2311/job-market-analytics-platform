import pandas as pd
import sqlite3

jobs = [
    {
        "title": "Data Analyst",
        "company": "Google",
        "location": "Bangalore",
        "salary": 1200000,
        "skills": "SQL,Python,BigQuery"
    },
    {
        "title": "Software Engineer",
        "company": "Microsoft",
        "location": "Hyderabad",
        "salary": 1800000,
        "skills": "Java,Spring Boot,AWS"
    },
    {
        "title": "Data Engineer",
        "company": "Amazon",
        "location": "Bangalore",
        "salary": 1600000,
        "skills": "Python,SQL,AWS"
    }
]

df = pd.DataFrame(jobs)

conn = sqlite3.connect("jobs.db")

df.to_sql(
    "jobs",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("Data loaded into database")