# DataGuard AI: Data Dictionary

## Dataset Overview

Synthetic business transaction data used for data quality monitoring, analytics, and anomaly detection.

## Data Fields

| Field | Type | Description |
|---|---|---|
| transaction_id | String | Unique transaction identifier |
| customer_id | String | Customer identifier |
| transaction_date | Date | Transaction date |
| amount | Float | Transaction amount |
| category | String | Product category |
| status | String | Transaction processing status |
| quality_status | String | Data validation result |

## Business Rules

### Transaction ID
- Must be unique.
- Duplicate IDs are identified during validation.
- Duplicate records are removed during cleaning.

### Customer ID
- Must not be missing.
- Missing IDs require investigation.

### Transaction Amount
- Must be greater than zero.
- Zero or negative amounts require investigation.

### Category
Accepted values:
- Electronics
- Clothing
- Groceries
- Home

Category names are standardised during cleaning.

### Transaction Status
Accepted values:
- Completed
- Pending
- Refunded

Only completed transactions are included in revenue analysis.

### Quality Status
- Valid: Record passes implemented validation rules.
- Review Required: Record contains a detected data-quality issue.

## Machine Learning

Isolation Forest identifies statistically unusual transaction amounts.

Anomalies are flagged for investigation and are not automatically classified as fraudulent.

## Data Governance

- Dataset is entirely synthetic.
- Original records are preserved.
- Data cleaning is reproducible.
- Validation rules are documented.
- Exception reports support investigation.
- Automated tests verify selected data-quality requirements.

## Limitations

This project demonstrates data governance principles but does not implement a complete enterprise governance framework.