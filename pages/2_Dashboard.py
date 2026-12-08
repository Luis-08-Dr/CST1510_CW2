
"""
pages/2_Dashboard.py - Week 11: numbers and charts about the data.
"""

# Question: Which continent has the highest average population?

import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")
require_login()

st.title("Country Population Dashboard")
st.write("Which continent has the highest average population?")

conn = connect_database()
df = get_all_records(conn)
conn.close()

if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

# Choose what to look at
category = "continent"
value = "population"

# Filter countries by continent
choices = sorted(df[category].dropna().unique())

chosen = st.sidebar.multiselect(
    "Select continents", choices, default=choices
)

df = df[df[category].isin(chosen)].dropna(subset=[value])

if df.empty:
    st.warning("No rows match these filters.")
    st.stop()

# Calculate the average population for each continent
average_population = df.groupby(category)[value].mean()

# Identify the continent with the highest average population
highest_continent = average_population.idxmax()

# Headline numbers
c1, c2, c3 = st.columns(3)

c1.metric("Total countries", len(df))
c2.metric("Highest average continent", highest_continent)
c3.metric("Highest average population", round(average_population.max(), 2))

# Charts
left, right = st.columns(2)

left.subheader("Number of countries per continent")
left.bar_chart(df[category].value_counts())

right.subheader("Average population per continent")
right.bar_chart(average_population)

# Display the average population of each continent
st.subheader("Average population results")
st.dataframe(average_population.sort_values(ascending=False))

# Answer the dashboard question
st.success(
    f"{highest_continent} has the highest average population "
    f"among the selected continents, with "
    f"{average_population.max():,.0f} people per country."
)