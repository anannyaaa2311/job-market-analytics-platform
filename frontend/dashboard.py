import streamlit as st
import pandas as pd
import plotly.express as px

import requests

response = requests.get(
    "http://127.0.0.1:5000/jobs"
)

df = pd.DataFrame(
    response.json()
)

min_salary = int(df["salary"].min())
max_salary = int(df["salary"].max())

salary_range = st.slider(
    "Salary Range",
    min_salary,
    max_salary,
    (min_salary, max_salary)
)

df = df[
    (df["salary"] >= salary_range[0]) &
    (df["salary"] <= salary_range[1])
]

skill_search = st.text_input(
    "Search Skill"
)

if skill_search:
    df = df[
        df["skills"]
        .str.contains(
            skill_search,
            case=False,
            na=False
        )
    ]

role = st.selectbox(
    "Select Role",
    ["All"] + sorted(df["title"].unique())
)

if role != "All":
    df = df[df["title"] == role]

col1, col2, col3 = st.columns(3)

col1.metric("Total Jobs", len(df))
col2.metric("Companies", df["company"].nunique())
col3.metric("Locations", df["location"].nunique())

st.title("Job Market Analytics Dashboard")

st.subheader("Dataset")

st.dataframe(df)

avg_salary = (
    df.groupby("title")["salary"]
    .mean()
    .reset_index()
)

fig = px.bar(
    avg_salary,
    x="title",
    y="salary",
    title="Average Salary by Role"
)

st.plotly_chart(fig)

skills = []

for skill_list in df["skills"]:
    skills.extend(skill_list.split(","))

skill_df = (
    pd.Series(skills)
    .value_counts()
    .reset_index()
)

skill_df.columns = ["Skill", "Count"]

fig2 = px.bar(
    skill_df,
    x="Skill",
    y="Count",
    title="Most In-Demand Skills"
)

st.plotly_chart(fig2)

st.subheader("Top Hiring Companies")

company_df = (
    df["company"]
    .value_counts()
    .reset_index()
)

company_df.columns = ["Company", "Jobs"]

fig3 = px.bar(
    company_df,
    x="Company",
    y="Jobs",
    title="Jobs by Company"
)

st.plotly_chart(fig3)

st.subheader("Jobs by Location")

location_df = (
    df["location"]
    .value_counts()
    .reset_index()
)

location_df.columns = ["Location", "Jobs"]

fig4 = px.pie(
    location_df,
    names="Location",
    values="Jobs",
    title="Location Distribution"
)

st.plotly_chart(fig4)

csv = df.to_csv(index=False)

st.download_button(
    label="Download Filtered Data",
    data=csv,
    file_name="filtered_jobs.csv",
    mime="text/csv"
)