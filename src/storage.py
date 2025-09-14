"""
storage.py
Handles storing and loading transactions.
Supports SQLite database or CSV file.
"""

# 1. Import necessary libraries
# - pandas for CSV or data manipulation
# - sqlite3 for database operations
# - os for file paths

# 2. Define function save_transactions(transactions)
# Steps:
# - Accept a list of transactions (list of dicts) from Plaid
# - Decide storage type (CSV or SQLite)
# - If CSV:
#     - Create 'data/transactions.csv' if it doesn’t exist
#     - Append new transactions
# - If SQLite:
#     - Create 'data/transactions.db' if it doesn’t exist
#     - Create table with columns: date, amount, merchant, category
#     - Insert new transactions, avoiding duplicates
# - Return success/failure message

# 3. Define function load_transactions()
# Steps:
# - Read from CSV or SQLite
# - Return as pandas DataFrame or list of dicts
# - Include error handling for missing file or empty DB

# Example function skeleton:
def save_transactions(transactions):
    """
    Save transactions to CSV or SQLite.
    Steps:
    1. Check storage method (CSV/DB)
    2. Write transactions to storage
    3. Handle duplicates and errors
    """
    pass

def load_transactions():
    """
    Load transactions from storage.
    Steps:
    1. Read CSV or DB
    2. Return as DataFrame or list of dicts
    3. Handle missing file / empty data
    """
    pass