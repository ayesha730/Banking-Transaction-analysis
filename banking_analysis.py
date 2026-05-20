from pyspark.sql import SparkSession
from pyspark.sql.functions import col
from pyspark.sql.functions import sum, count, round

# Step 1: Start Spark Session
spark = SparkSession.builder \
    .appName("Banking Transaction Analysis") \
    .getOrCreate()

# Reduce log noise
spark.sparkContext.setLogLevel("ERROR")

# Step 2: Load the CSV dataset
df = spark.read.csv(
    "banking_transactions.csv",
    header=True,
    inferSchema=True
)

# Step 3: Explore the data
print("=" * 50)
print("SCHEMA:")
print("=" * 50)
df.printSchema()

print("=" * 50)
print("TOTAL RECORDS:", df.count())
print("=" * 50)

print("\nFIRST 10 ROWS:")
df.show(10)

print("\nBASIC STATISTICS:")
df.describe("amount").show()

# ---- STEP 4: Detect High-Value Transactions ----

# Set threshold (mean is ~25k, so we flag above 40,000)
THRESHOLD = 40000

print("=" * 50)
print(f"HIGH-VALUE TRANSACTIONS (Amount > {THRESHOLD})")
print("=" * 50)

suspicious_df = df.filter(col("amount") > THRESHOLD)

suspicious_df.show(50)

print(f"Total Suspicious Transactions Found: {suspicious_df.count()}")

# Further filter: only COMPLETED ones (more dangerous)
print("\nSUSPICIOUS + COMPLETED STATUS ONLY:")
suspicious_completed = suspicious_df.filter(col("status") == "completed")
suspicious_completed.show()
print(f"Total: {suspicious_completed.count()}")

# ---- STEP 5: Group by Account & Calculate Total Balance ----

print("=" * 50)
print("ACCOUNT-WISE SUMMARY (Total Balance & Transactions)")
print("=" * 50)

account_summary = df.groupBy("account_id") \
    .agg(
        count("transaction_id").alias("total_transactions"),
        round(sum("amount"), 2).alias("total_balance")
    ) \
    .orderBy("total_balance", ascending=False)

account_summary.show(50)

# Accounts with highest total balance (top 10)
print("=" * 50)
print("TOP 10 HIGHEST BALANCE ACCOUNTS:")
print("=" * 50)
account_summary.show(10)

# Flag accounts with total balance > 500,000 (suspicious accounts)
print("=" * 50)
print("SUSPICIOUS ACCOUNTS (Total Balance > 500,000):")
print("=" * 50)
suspicious_accounts = account_summary.filter(col("total_balance") > 500000)
suspicious_accounts.show()
print(f"Total Suspicious Accounts: {suspicious_accounts.count()}")

# ---- STEP 6: Save Results ----

# Save suspicious transactions to CSV
suspicious_df.toPandas().to_csv("suspicious_transactions.csv", index=False)
print("suspicious_transactions.csv saved!")

# Save account summary to CSV
account_summary.toPandas().to_csv("account_summary.csv", index=False)
print("account_summary.csv saved!")

print("\nAll results saved successfully!")