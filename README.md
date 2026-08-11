# Flipkart Transaction Data Analysis (Jan 2024 – Apr 2024)

An enterprise-grade, end-to-end Data Analyst portfolio project examining **52,000 e-commerce transactions** worth **₹721.56 Million** across 9 major product categories in India.

![Project Banner](https://img.shields.io/badge/Project-Flipkart_E--Commerce_Analytics-blue?style=for-the-badge&logo=flipkart)
![Tools](https://img.shields.io/badge/Tools-SQL_Server_%7C_Python_%7C_Power_BI_%7C_Excel_%7C_React-orange?style=for-the-badge)

---

## 📌 Executive Summary & Key Metrics

| Metric | Value | Business Description |
| :--- | :--- | :--- |
| **Total Gross Merchandise Value (GMV)** | **₹721,563,054.40** | Total revenue generated across Q1 2024 (Jan 1 – Apr 30, 2024) |
| **Total Net Profit** | **₹117,873,903.28** | Overall profit after discounts and shipping allowances |
| **Net Profit Margin %** | **16.34%** | Healthy e-commerce baseline profit margin |
| **Total Transactions** | **52,000 Orders** | Processed across 4,000 unique customer profiles |
| **Average Order Value (AOV)** | **₹13,876.21** | Driven primarily by Electronics & Large Appliances |
| **Order Cancellation Rate** | **12.66%** | 6,583 orders cancelled prior to fulfillment |
| **Order Return Rate** | **12.32%** | 6,406 orders returned to warehouse post-delivery |
| **Average Customer Rating** | **3.59 / 5.0** | Aggregated customer feedback rating |

---

## 📁 Repository Directory Structure

```
Flipkart-Transaction-Analysis/
│
├── Dataset/
│   └── flipkart_transactions_jan_apr_2024.csv    # 52,000 rows x 28 columns (Jan-Apr 2024)
│
├── SQL/
│   ├── 01_schema_and_import.sql                  # SQL Server DDL & Bulk Insert Script
│   ├── 02_data_cleaning.sql                      # SQL Data Audit & Formatting
│   └── 03_100_sql_interview_questions.sql        # 100 Categorized SQL Queries & Interview Qs
│
├── Excel/
│   ├── 01_excel_cleaning_and_formulas.md         # XLOOKUP, SUMIFS, Pivot Tables Guide
│   └── 02_pivot_tables_and_dashboard_guide.md    # Interactive Excel Dashboard Layout
│
├── Python/
│   ├── flipkart_eda_analysis.py                  # Pandas / NumPy EDA Script
│   └── flipkart_eda_std.py                       # Pure Python Standard Library EDA Script
│
├── PowerBI/
│   └── powerbi_dashboard_specification.md        # 5-Page Dashboard Specification & DAX Formulas
│
├── backend/
│   ├── db_manager.py                             # SQLite Ingestion & Indexing Engine
│   ├── server.py                                 # Flask REST API Backend
│   └── transactions.db                           # Local SQLite Database
│
├── frontend/                                     # Vite + React Interactive Web Dashboard
│   ├── src/
│   │   ├── App.jsx                               # Main Dashboard Component & SQL Explorer
│   │   └── index.css                             # Glassmorphism Dark Theme Styling
│   └── package.json
│
├── Reports/
│   ├── business_insights_and_recommendations.md  # Executive Business Report & Action Plan
│   └── interview_prep_and_resume.md              # ATS Resume Snippets & 30 Interview Answers
│
├── run_dashboard.py                              # Master Application Launcher
├── generate_jan_apr_2024_dataset.py              # Reproducible Dataset Generator
└── README.md                                     # Project Documentation
```

---

## 🛠️ Tech Stack & Tools Used

- **SQL Server (T-SQL)**: Database schema design, window functions (`DENSE_RANK`, `LAG`, `ROW_NUMBER`), CTEs, stored procedures, views.
- **Python (Pandas, NumPy, Flask, SQLite)**: Data transformation, outlier analysis, feature engineering, and REST API development.
- **Vite + React (JavaScript, CSS, Chart.js, Lucide Icons)**: Interactive, modern glassmorphic web analytics portal with built-in SQL Explorer tool.
- **Power BI & Excel**: DAX measures, time-intelligence formulas, star-schema data modeling, pivot tables, and interactive dashboards.

---

## 💡 Key Business Questions & Strategic Insights

1. **Top Revenue Category**: **Electronics** accounted for **₹408.60 Million** (56.6% of total GMV), followed by **Appliances** (**₹213.81 Million**).
2. **Most Popular Payment Method**: **UPI** led all payment options at **35.2%** of total volume, followed by Credit Card (25.1%) and Debit Card (14.8%).
3. **Top Performing Region**: **East Region** generated the highest overall profit (**₹24.42 Million**), while **Maharashtra** was the top-selling state (**₹38.50 Million**).
4. **Fulfillment Bottlenecks**: Cancellations and returns account for ~25% of total order volume, incurring estimated reverse logistics costs of ₹15M+.

---

## 🚀 How to Run the Application

To launch the live Web Analytics Dashboard and SQL Explorer:

```bash
# 1. Navigate to project root directory
cd c:\Users\HP\Downloads\flipkart_transactions_project\flipkart_transactions_project

# 2. Run the unified launcher script
python run_dashboard.py
```

The script will automatically initialize the database, start the Flask backend API on `http://127.0.0.1:5000`, start the Vite dev server, and open the dashboard in your web browser!

---

## 📝 Resume Bullet Points

- **End-to-End E-Commerce Data Analytics Suite**: Built an enterprise analytics pipeline in SQL Server, Python, and Power BI analyzing 52,000 transactions worth ₹721.5M across Q1 2024.
- **Advanced SQL Querying**: Executed 100+ SQL queries utilizing CTEs, window functions (`ROW_NUMBER`, `DENSE_RANK`, `LAG`), and stored procedures to conduct RFM customer segmentation and MoM growth modeling.
- **Interactive Web Dashboard**: Developed a full-stack Flask + React web analytics portal with sub-10ms query execution and live custom SQL query runner.
