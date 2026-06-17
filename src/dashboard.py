import streamlit as st
import pandas as pd
import plotly.express as px

# Page Config
st.set_page_config(
    page_title="Student Career Analysis Dashboard",
    layout="wide"
)

# Load Dataset
df = pd.read_excel("../data/Power BI Updated Data analyst Data.xlsx")

# Title
st.title("🎓 Student Career Analysis Dashboard")
st.markdown(
    "Analysis of Academic Performance, Family Income and Expected Salary"
)

# Sidebar Filters
st.sidebar.header("Filters")

selected_city = st.sidebar.multiselect(
    "Select City",
    df["City"].dropna().unique(),
    default=df["City"].dropna().unique()
)

filtered_df = df[df["City"].isin(selected_city)]

# KPI Cards
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Students", len(filtered_df))

with col2:
    st.metric(
        "Average CGPA",
        round(filtered_df["CGPA"].mean(), 2)
    )

with col3:
    st.metric(
        "Average Salary (LPA)",
        round(filtered_df["Expected salary (Lac)"].mean(), 2)
    )

# Graduation Year Chart
st.subheader("Students by Graduation Year")

year_count = (
    filtered_df["Year of Graduation"]
    .value_counts()
    .reset_index()
)

year_count.columns = ["Year", "Students"]

fig1 = px.bar(
    year_count,
    x="Year",
    y="Students",
    title="Students by Graduation Year"
)

st.plotly_chart(fig1, use_container_width=True)

# Family Income Distribution
st.subheader("Family Income Distribution")

fig2 = px.pie(
    filtered_df,
    names="Family Income",
    title="Family Income Distribution"
)

st.plotly_chart(fig2, use_container_width=True)

# CGPA vs Salary
st.subheader("CGPA vs Expected Salary")

fig3 = px.scatter(
    filtered_df,
    x="CGPA",
    y="Expected salary (Lac)",
    color="Leadership- skills",
    title="CGPA vs Expected Salary"
)

st.plotly_chart(fig3, use_container_width=True)

# Python Experience vs Salary
st.subheader("Python Experience vs Salary")

fig4 = px.scatter(
    filtered_df,
    x="Experience with python (Months)",
    y="Expected salary (Lac)",
    title="Python Experience vs Salary"
)

st.plotly_chart(fig4, use_container_width=True)

# Leadership vs Salary
st.subheader("Leadership Skills vs Average Salary")

lead_salary = (
    filtered_df.groupby("Leadership- skills")
    ["Expected salary (Lac)"]
    .mean()
    .reset_index()
)

fig5 = px.bar(
    lead_salary,
    x="Leadership- skills",
    y="Expected salary (Lac)",
    title="Leadership Skills vs Salary"
)

st.plotly_chart(fig5, use_container_width=True)

# Top Cities
st.subheader("Top 10 Cities by Student Count")

city_count = (
    filtered_df["City"]
    .value_counts()
    .head(10)
    .reset_index()
)

city_count.columns = ["City", "Students"]

fig6 = px.bar(
    city_count,
    x="City",
    y="Students",
    title="Top 10 Cities"
)

st.plotly_chart(fig6, use_container_width=True)

# Missing Values
st.subheader("Missing Values Summary")

missing_df = df.isnull().sum().reset_index()
missing_df.columns = ["Column", "Missing Values"]

st.dataframe(missing_df)

# Dataset Preview
st.subheader("Dataset Preview")

st.dataframe(filtered_df.head(20))

# Key Insights
st.subheader("Key Insights")

st.success("""
1. Average CGPA of students is approximately 8.04.

2. Average expected salary is approximately 13.94 LPA.

3. Students with more Python experience tend to expect higher salaries.

4. Leadership skills positively influence salary expectations.

5. Family income shows variation across students.

6. Graduation year distribution highlights the majority student batches.
""")