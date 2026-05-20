import pandas as pd
import random
from datetime import datetime, timedelta

# For reproducibility
random.seed(42)

# Settings
num_transactions = 1000
account_ids = [f"ACC{str(i).zfill(4)}" for i in range(1, 51)]  # 50 accounts
transaction_types = ["deposit", "withdrawal", "transfer"]

# Generate transactions
transactions = []
start_date = datetime(2024, 1, 1)

for i in range(1, num_transactions + 1):
    txn = {
        "transaction_id": f"TXN{str(i).zfill(5)}",
        "account_id": random.choice(account_ids),
        "transaction_type": random.choice(transaction_types),
        "amount": round(random.uniform(10, 50000), 2),  # $10 to $50,000
        "date": (start_date + timedelta(days=random.randint(0, 364))).strftime("%Y-%m-%d"),
        "location": random.choice(["Karachi", "Lahore", "Islamabad", "Peshawar", "Quetta"]),
        "status": random.choice(["completed", "pending", "failed"])
    }
    transactions.append(txn)

# Save to CSV
df = pd.DataFrame(transactions)
df.to_csv("banking_transactions.csv", index=False)

print("Dataset created successfully!")
print(f"Total records: {len(df)}")
print("\nFirst 5 rows:")
print(df.head())