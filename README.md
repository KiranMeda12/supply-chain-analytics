# End-to-End Supply Chain & Inventory Analytics

## 📌 Project Overview
This project is an industry-level **Supply Chain & Inventory Analytics** solution. It involves generating and cleaning dummy data using Python, designing an optimized MySQL database for storage, writing advanced SQL analytical queries, building Machine Learning models for demand forecasting and delay prediction, and visualizing KPIs in a comprehensive 5-page Power BI dashboard.

## 🏗️ Project Architecture
1. **Data Engineering (Python)**: Generated 10,000+ records of synthetic supply chain data. Cleaned and preprocessed using Pandas/NumPy.
2. **Database Management (MySQL)**: Designed a relational database schema. Wrote advanced SQL queries (CTEs, Window Functions) to extract business insights.
3. **Machine Learning (Python/Scikit-Learn/Statsmodels)**: 
   - Time-series forecasting for inventory demand.
   - Random Forest classification model to predict delivery delays based on supplier, warehouse, and product features.
4. **Business Intelligence (Power BI)**: Developed an interactive dashboard with advanced DAX measures to track logistics performance, inventory turnover, and supplier reliability.

## 📂 Repository Structure
```
supply_chain_analytics/
│
├── data/                    # Contains raw and processed CSV datasets
├── sql/                     # MySQL Schema and Advanced Analytical Queries
├── python/                  # Python scripts for ETL and Machine Learning
├── power_bi/                # DAX measures and Dashboard design documentation
├── excel/                   # Guidelines for advanced Excel & Pivot reporting
├── docs/                    # Career assets (Resume points, Interview Q&A)
└── README.md                # Project documentation
```

## 🛠️ Tech Stack
- **Languages**: Python, SQL, DAX, VBA (optional for Excel)
- **Database**: MySQL Server
- **Libraries**: Pandas, NumPy, Scikit-Learn, Statsmodels, Joblib
- **Tools**: Power BI, Advanced Excel (Power Query, Power Pivot)

## 🚀 How to Run the Project

### 1. Data Generation & Cleaning
Ensure you have Python installed. Navigate to the `python/` directory and run:
```bash
pip install pandas numpy scikit-learn statsmodels joblib
python data_generation.py
python data_cleaning.py
```
This will populate the `data/raw/` and `data/processed/` folders.

### 2. Database Setup
- Open your MySQL client (e.g., MySQL Workbench).
- Execute the `sql/schema.sql` script to create the tables.
- Load the processed CSV files into the database.
- Run `sql/analytical_queries.sql` to view advanced business insights.

### 3. Machine Learning Models
Run the ML scripts to generate predictions and forecasts:
```bash
python demand_forecast.py
python delay_prediction.py
```
This will save a trained `.pkl` model and forecast results in the `data/processed/` folder.

### 4. Power BI Dashboard
- Open Power BI Desktop.
- Import the processed CSVs or connect directly to your MySQL database.
- Implement the DAX measures from `power_bi/dax_measures.md`.
- Follow the layout guidelines in `power_bi/dashboard_design.md` to build the visualizations.

## 📈 Key Insights & Business Value
- **Optimized Inventory**: Identified products needing immediate reorder, calculating estimated capital requirements.
- **Supplier Accountability**: Ranked suppliers based on a custom defect/delay rate, allowing the procurement team to renegotiate contracts.
- **Logistics Efficiency**: Developed a predictive model to flag likely-to-be-delayed orders *before* they miss their SLA, improving customer satisfaction.

## 🤝 Connect
Feel free to fork this repository, submit PRs, or contact me if you have any questions!
