# DataGuard AI

An automated business data quality monitoring and anomaly detection system built using Python, SQL, and machine learning.

## Business Problem

Businesses rely on accurate transaction data for financial reporting and decision-making.

Duplicate transactions, missing customer information, invalid amounts, and inconsistent categories can compromise reporting accuracy.

DataGuard AI identifies these issues automatically and provides actionable reports.

## Technologies

- Python
- pandas and NumPy
- SQLite
- scikit-learn
- Isolation Forest
- Streamlit
- pytest

## Features

1. Synthetic transaction data generation
2. Automated data quality validation
3. Duplicate transaction detection
4. Data cleaning and standardisation
5. Exception reporting
6. Revenue analysis using Python and SQL
7. Machine learning-based anomaly detection
8. Interactive Streamlit dashboard
9. Automated data quality tests

## Dataset

The project uses 1,010 synthetic transaction records.

Initial data quality checks identified:
- 10 duplicate transactions
- 10 missing customer IDs
- 10 negative transaction amounts
- 10 inconsistent category labels

After deduplication:
- 1,000 unique transactions
- 980 valid records
- 20 records requiring review

## Machine Learning

Isolation Forest identifies unusual transaction amounts.

- Transactions analysed: 980
- Anomalies flagged: 30
- Contamination parameter: 0.03

Flagged anomalies require investigation and do not necessarily indicate fraud.

## Dashboard

The Streamlit dashboard provides:

- Transaction quality metrics
- Revenue analysis by category
- Transaction status distribution
- Data quality exception reports
- Machine learning anomaly results
- Downloadable CSV reports
### Dashboard Overview

![Dashboard Overview](screenshots/dashboard_overview.png)

### Machine Learning Anomaly Detection

![Anomaly Detection](screenshots/anomaly_detection.png)


## Installation

Create and activate a Python virtual environment.

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Project

Execute scripts in this order:

```bash
python src/generate_data.py
python src/validate_data.py
python src/clean_data.py
python src/exception_report.py
python src/business_analysis.py
python src/anomaly_detection.py
python src/sql_analysis.py
```

Launch the dashboard:

```bash
streamlit run dashboard.py
```

Run automated tests:

```bash
python -m pytest tests/ -v
```

## Limitations

- All transaction data is synthetic.
- The anomaly detection model uses transaction amounts only.
- Anomaly detection results are exploratory, not evidence of fraud.
- The system is a portfolio prototype, not a production deployment.

## Project Type

Independent Data Analytics and Machine Learning Portfolio Project.