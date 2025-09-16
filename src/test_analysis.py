"""
test_analysis.py
Tests for analysis.py functions using sample transaction data.
"""

import analysis
import datetime as dt

# Sample data
transactions = [
    {"date": "2025-09-01", "amount": 20.50, "merchant": "Starbucks", "category": "Coffee"},
    {"date": "2025-09-01", "amount": 100.00, "merchant": "Amazon", "category": "Shopping"},
    {"date": "2025-09-02", "amount": 45.00, "merchant": "Uber", "category": "Transport"},
    {"date": "2025-09-02", "amount": 12.00, "merchant": "Subway", "category": "Food"},
    {"date": "2025-09-03", "amount": 200.00, "merchant": "BestBuy", "category": "Shopping"},
    {"date": "2025-09-04", "amount": 9.00, "merchant": "Starbucks", "category": "Coffee"},
    {"date": "2025-09-05", "amount": 15.00, "merchant": "Subway", "category": "Food"},
    {"date": "2025-09-05", "amount": 80.00, "merchant": "Amazon", "category": "Shopping"},
]

def test_summarize_by_category():
    print("=== Spending by Category ===")
    print(analysis.summarize_by_category(transactions))
    print()

def test_summarize_by_merchant():
    print("=== Spending by Merchant ===")
    print(analysis.summarize_by_merchant(transactions))
    print()

def test_summarize_by_time():
    print("=== Spending by Month ===")
    print(analysis.summarize_by_time(transactions, freq="M"))
    print()

    print("=== Spending by Day ===")
    print(analysis.summarize_by_time(transactions, freq="D"))
    print()

def test_top_n_transactions():
    print("=== Top 3 Transactions ===")
    print(analysis.top_n_transactions(transactions, n=3))
    print()

def test_total_spending_in_range():
    print("=== Spending from 2025-09-01 to 2025-09-03 ===")
    print(analysis.total_spending_in_range(transactions, "2025-09-01", "2025-09-03"))
    print()

if __name__ == "__main__":
    test_summarize_by_category()
    test_summarize_by_merchant()
    test_summarize_by_time()
    test_top_n_transactions()
    test_total_spending_in_range()
