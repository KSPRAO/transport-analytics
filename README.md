# 🚌 Business Transport Operations Analytics

An end-to-end automated analytics pipeline that extracts employee transport data from a SQL database, generates Excel reports, visualizes insights via an interactive Streamlit dashboard, and produces AI-generated business recommendations using Google Gemini.

---

## 📸 Dashboard Preview

> Run the app locally to see the full interactive dashboard with KPI cards, charts, and AI insights.

---

## 🧰 Tech Stack

| Layer | Tool |
|---|---|
| Database | SQLite (via `sqlite3`) |
| Data Processing | Pandas |
| Excel Export | openpyxl |
| Visualization | Streamlit + Plotly |
| AI Insights | Google Gemini 2.5 Flash |
| Secret Management | python-dotenv |

---

## 📁 Project Structure

```
transport-analytics/
├── main.py                        # Core pipeline: SQL → Excel → AI
├── dashboard.py                   # Streamlit dashboard
├── .env                           # API keys (never committed)
├── .gitignore                     # Ignores .env, venv, DB file
├── requirements.txt               # All dependencies
├── operations_data.db             # Auto-generated SQLite database
└── Business_Operations_Report.xlsx  # Auto-generated Excel report
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/transport-analytics.git
cd transport-analytics
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

Create a `.env` file in the root of the project:

```
GEMINI_API_KEY=your_gemini_api_key_here
```

> Get your Gemini API key from [Google AI Studio](https://aistudio.google.com)

---

## 🚀 Running the Project

### Option A — Run the full pipeline (SQL + Excel + AI in terminal)

```bash
python main.py
```

**Outputs:**
- `operations_data.db` — SQLite database with mock employee/trip data
- `Business_Operations_Report.xlsx` — Excel report with two sheets:
  - `Raw_Data` — full joined dataset
  - `Department_Summary` — aggregated by department

### Option B — Launch the interactive dashboard

```bash
streamlit run dashboard.py
```

Opens at `http://localhost:8501` in your browser.

---

## 📊 Dashboard Features

- **KPI Cards** — Total Trips, Total Cost, No-Shows, Departments
- **Bar Chart** — Cost breakdown by department
- **Pie Chart** — Trip status distribution (Completed vs No Show)
- **No-Show Analysis** — Per department bar chart
- **Trip Volume** — Trips per department
- **Raw Data Table** — Scrollable full dataset
- **AI Insights Button** — Click to generate a live Gemini-powered business email with cost-reduction recommendations

---

## 🤖 AI Prompt Engineering

The AI section uses a structured prompt with:
- **Persona** — Expert Business Analyst
- **Data context** — Department-level cost summary
- **Specific tasks** — Identify top spend, find inefficiencies, give 3 recommendations
- **Output format** — Professional business email

---

## 📦 Requirements

All dependencies are listed in `requirements.txt`. Key packages:

```
pandas
openpyxl
streamlit
plotly
google-genai
python-dotenv
```

---

## 🔒 Security Notes

- Never commit your `.env` file — it's listed in `.gitignore`
- Never hardcode API keys directly in source code
- Rotate your API key if accidentally exposed

---

## 👤 Author

**K. Sai Prasanna Rao**  
[GitHub](https://github.com/KSPRAO) · [LinkedIn](https://linkedin.com/in/k-sai-prasanna-rao) · kottesaiprasannarao@gmail.com
