from dotenv import load_dotenv
load_dotenv()
import sqlite3
import pandas as pd
from google import genai
from datetime import datetime
import os

# ==========================================
# STEP 1: SQL Data Extraction (Mock Database Setup & Querying)
# ==========================================
def setup_mock_database():
    """Sets up a mock SQLite database representing employee transport data."""
    conn = sqlite3.connect('operations_data.db')
    cursor = conn.cursor()
    
    # Create tables
    cursor.execute('''CREATE TABLE IF NOT EXISTS trips 
                      (trip_id INTEGER, emp_id INTEGER, cost REAL, status TEXT, date TEXT)''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS employees 
                      (emp_id INTEGER, name TEXT, department TEXT)''')
    
    # Insert sample data if empty
    cursor.execute("SELECT COUNT(*) FROM trips")
    if cursor.fetchone()[0] == 0:
        trips_data = [(1, 101, 450.50, 'Completed', '2023-10-01'),
                      (2, 102, 320.00, 'Completed', '2023-10-01'),
                      (3, 101, 0.00, 'No Show', '2023-10-02'),
                      (4, 103, 500.00, 'Completed', '2023-10-02')]
        emp_data = [(101, 'Alice', 'Engineering'), 
                    (102, 'Bob', 'Sales'), 
                    (103, 'Charlie', 'HR')]
        
        cursor.executemany("INSERT INTO trips VALUES (?, ?, ?, ?, ?)", trips_data)
        cursor.executemany("INSERT INTO employees VALUES (?, ?, ?)", emp_data)
        conn.commit()
    
    return conn

def extract_data(conn):
    """Executes a SQL query to extract and analyze data."""
    query = """
        SELECT 
            t.trip_id, t.emp_id, e.name, e.department, t.cost, t.status, t.date
        FROM trips t
        JOIN employees e ON t.emp_id = e.emp_id
    """
    df = pd.read_sql_query(query, conn)
    return df

# ==========================================
# STEP 2: Python Data Analysis & Excel Reporting (VLOOKUP & Pivots)
# ==========================================
def generate_excel_report(df, filename="Business_Operations_Report.xlsx"):
    """
    Automates data processing and exports to Excel.
    Note: In a real-world scenario, you would open this Excel file, 
    use VLOOKUP to map external data, and create Pivot Tables. 
    Here, we prep the data perfectly for that workflow.
    """
    # Python Data Transformation
    summary_df = df.groupby('department').agg(
        Total_Cost=('cost', 'sum'),
        Total_Trips=('trip_id', 'count'),
        No_Shows=('status', lambda x: (x == 'No Show').sum())
    ).reset_index()

    # Exporting to Excel with multiple sheets
    with pd.ExcelWriter(filename, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Raw_Data', index=False)
        summary_df.to_excel(writer, sheet_name='Department_Summary', index=False)
    
    print(f"[+] Excel report generated: {filename}")
    print("[!] Ready for Power BI ingestion and advanced Pivot Table creation.")
    return summary_df

# ==========================================
# STEP 3: Prompt Engineering & AI-Assisted Workflow (Gemini)
# ==========================================
def generate_ai_insights(summary_df):
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("[-] GEMINI_API_KEY not found. Skipping AI generation.")
        return

    client = genai.Client(api_key=api_key)

    data_string = summary_df.to_string(index=False)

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

    print("\n[+] Sending Prompt to Gemini AI...")
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    print("\n" + "="*50)
    print("🤖 AI-ASSISTED BUSINESS INSIGHTS REPORT")
    print("="*50)
    print(response.text)
    print("="*50)

# ==========================================
# MAIN EXECUTION
# ==========================================
if __name__ == "__main__":
    # 1. SQL Extraction
    conn = setup_mock_database()
    operations_df = extract_data(conn)
    
    # 2. Python/Excel Workflow
    dept_summary = generate_excel_report(operations_df)
    
    # 3. AI Analysis
    generate_ai_insights(dept_summary)
    
    conn.close()