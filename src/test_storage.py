# Test if storage.py works properly

from storage import add_transactions, get_transactions, save_transactions_to_file, load_transactions_from_file
from datetime import date

# -----------------------
# Sample transactions to test
# -----------------------
sample_txns = [
    {"date": "2025-09-15", "amount": 50.0, "merchant": "Starbucks", "category": "Food & Drink"},
    {"date": "2025-09-14", "amount": 120.0, "merchant": "Amazon", "category": "Shopping"},
    {"date": "2025-09-13", "amount": 500.0, "merchant": "Rent", "category": "Housing"},
    {"date": "2025-09-13", "amount": 25.0, "merchant": "Uber", "category": "Transport"}
]

# -----------------------
# Add transactions to storage
# -----------------------
add_transactions(sample_txns)
print("✅ Added sample transactions.")

# -----------------------
# Retrieve all transactions
# -----------------------
all_txns = get_transactions()
print("\nAll transactions:")
for t in all_txns:
    print(t)

# -----------------------
# Retrieve transactions in a date range
# -----------------------
filtered_txns = get_transactions(start_date=date(2025, 9, 14), end_date=date(2025, 9, 15))
print("\nTransactions from 2025-09-14 to 2025-09-15:")
for t in filtered_txns:
    print(t)

# -----------------------
# Save to JSON file
# -----------------------
save_transactions_to_file("test_transactions.json")

# -----------------------
# Clear in-memory storage and reload from file
# -----------------------
print("\nClearing storage and reloading from file...")
load_transactions_from_file("test_transactions.json")

print()

