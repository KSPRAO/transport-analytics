from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3
import os
from google import genai

# ── Page Config ──────────────────────────────────────────
st.set_page_config(page_title="Transport Analytics", layout="wide")
st.title("🚌 Business Transport Operations Dashboard")

# ── Load Data from DB ─────────────────────────────────────
@st.cache_data
def load_data():
    conn = sqlite3.connect("operations_data.db")
    df = pd.read_sql_query("""
        SELECT t.trip_id, t.emp_id, e.name, e.department, t.cost, t.status, t.date
        FROM trips t
        JOIN employees e ON t.emp_id = e.emp_id
    """, conn)
    conn.close()
    return df

df = load_data()

# ── Summary ───────────────────────────────────────────────
summary = df.groupby("department").agg(
    Total_Cost=("cost", "sum"),
    Total_Trips=("trip_id", "count"),
    No_Shows=("status", lambda x: (x == "No Show").sum())
).reset_index()

# ── KPI Cards ─────────────────────────────────────────────
st.subheader("📊 Key Metrics")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Trips", len(df))
col2.metric("Total Cost", f"${df['cost'].sum():,.2f}")
col3.metric("No Shows", len(df[df["status"] == "No Show"]))
col4.metric("Departments", df["department"].nunique())

st.divider()

# ── Charts ────────────────────────────────────────────────
st.subheader("📈 Visualizations")

col1, col2 = st.columns(2)

with col1:
    fig1 = px.bar(summary, x="department", y="Total_Cost",
                  title="Total Cost by Department",
                  color="department", text="Total_Cost")
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    fig2 = px.pie(df, names="status", title="Trip Status Breakdown")
    st.plotly_chart(fig2, use_container_width=True)

col3, col4 = st.columns(2)

with col3:
    fig3 = px.bar(summary, x="department", y="No_Shows",
                  title="No Shows by Department",
                  color="department")
    st.plotly_chart(fig3, use_container_width=True)

with col4:
    fig4 = px.bar(summary, x="department", y="Total_Trips",
                  title="Total Trips by Department",
                  color="department")
    st.plotly_chart(fig4, use_container_width=True)

st.divider()

# ── Raw Data Table ────────────────────────────────────────
st.subheader("🗃️ Raw Data")
st.dataframe(df, use_container_width=True)

st.divider()

# ── AI Insights ───────────────────────────────────────────
st.subheader("🤖 AI-Generated Business Insights")

if st.button("Generate AI Insights"):
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        st.error("GEMINI_API_KEY not found in .env")
    else:
        with st.spinner("Analyzing data with Gemini..."):
            client = genai.Client(api_key=api_key)
            data_string = summary.to_string(index=False)
            prompt = f"""
            You are an expert Business Analyst at a corporate transport logistics company.
            
            Here is the weekly transportation cost data grouped by department:
            {data_string}
            
            Task:
            1. Analyze the data and identify the department with the highest expenditure.
            2. Identify any operational inefficiencies (e.g., 'No Shows').
            3. Provide 3 actionable, bulleted recommendations to reduce costs.
            
            Format the output as a professional business email to the Head of Operations. Keep it concise.
            """
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )
            st.markdown(response.text)