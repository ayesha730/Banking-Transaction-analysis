# Banking Transaction Analysis — Project Documentation

## Overview
This project analyzes synthetic banking transactions using PySpark 
to detect suspicious high-value activity and summarize account balances.

## Tools & Technologies
- Python 3.x
- PySpark (Apache Spark)
- Pandas

## Dataset
- File: banking_transactions.csv
- Records: 1000 synthetic transactions
- Columns: transaction_id, account_id, transaction_type, 
           amount, date, location, status
- Accounts: 50 unique accounts (ACC0001–ACC0050)
- Date Range: January 2024 – December 2024

## Tasks Performed

### 1. Load Dataset
Loaded CSV into PySpark DataFrame with automatic schema inference.

### 2. Detect High-Value Transactions
- Threshold set at PKR 40,000
- Total suspicious transactions found: 194
- Completed high-value transactions: 67

### 3. Group by Account
Grouped all transactions by account_id using PySpark groupBy().

### 4. Calculate Total Balance
Aggregated total amount per account using sum().
- Total accounts analyzed: 50
- Suspicious accounts (balance > 500,000): 27
- Highest balance account: ACC0017 with 878,654.32

## Output Files
- suspicious_transactions.csv — All transactions above threshold
- account_summary.csv — Per-account transaction count and total balance

## How to Run
1. Install dependencies: pip install pyspark pandas
2. Run dataset creator: python create_dataset.py
3. Run analysis: python banking_analysis.py