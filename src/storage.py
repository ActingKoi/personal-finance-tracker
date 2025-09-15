"""
storage.py
Handles storage and retrieval of transactions for the personal finance tracker.
Includes deduplication to avoid duplicate entries.
"""

import json
from datetime import datetime, date
from typing import List, Dict

# -----------------------
# In-memory storage
# -----------------------
transactions: List[Dict] = []  # Global list to hold transaction dicts

# -----------------------
# Add transactions with deduplication
# -----------------------
def add_transactions(new_transactions: List[Dict]):
    """
    Add a list of transactions to in-memory storage.
    Ensures dates are datetime.date objects and prevents duplicates.
    
    Args:
        new_transactions (List[Dict]): Each dict should have keys:
            - date (str or datetime.date)
            - amount (float)
            - merchant (str)
            - category (str)
    """
    existing = {(txn['date'], txn['amount'], txn['merchant'], txn['category']) for txn in transactions}

    for txn in new_transactions:
        txn_copy = txn.copy()
        if isinstance(txn_copy['date'], str):
            txn_copy['date'] = datetime.strptime(txn_copy['date'], "%Y-%m-%d").date()
        txn_key = (txn_copy['date'], txn_copy['amount'], txn_copy['merchant'], txn_copy['category'])
        if txn_key not in existing:
            transactions.append(txn_copy)
            existing.add(txn_key)

# -----------------------
# Retrieve transactions
# -----------------------
def get_transactions(start_date: date = None, end_date: date = None) -> List[Dict]:
    """
    Retrieve transactions within an optional date range.
    
    Args:
        start_date (date, optional)
        end_date (date, optional)
    
    Returns:
        List[Dict]: Transactions matching the date range
    """
    filtered = []
    for txn in transactions:
        if start_date and txn['date'] < start_date:
            continue
        if end_date and txn['date'] > end_date:
            continue
        filtered.append(txn)
    return filtered

# -----------------------
# Persist transactions to a JSON file
# -----------------------
def save_transactions_to_file(file_path: str = "transactions.json"):
    """
    Save all stored transactions to a JSON file.
    """
    serializable_txns = []
    for txn in transactions:
        serializable_txns.append({
            **txn,
            "date": txn['date'].strftime("%Y-%m-%d")
        })
    with open(file_path, "w") as f:
        json.dump(serializable_txns, f, indent=2)
    print(f"✅ Saved {len(transactions)} transactions to {file_path}")

# -----------------------
# Load transactions from a JSON file (clears current storage)
# -----------------------
def load_transactions_from_file(file_path: str = "transactions.json"):
    """
    Load transactions from a JSON file into in-memory storage.
    Clears current storage first to avoid duplicates.
    """
    transactions.clear()  # remove current entries
    try:
        with open(file_path, "r") as f:
            loaded = json.load(f)
            add_transactions(loaded)
        print(f"✅ Loaded {len(loaded)} transactions from {file_path}")
    except FileNotFoundError:
        print(f"⚠️ {file_path} not found. Starting with empty storage.")
    except json.JSONDecodeError:
        print(f"⚠️ Failed to parse {file_path}. Starting with empty storage.")
