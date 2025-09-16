"""
analysis.py
Generates summaries of spending from transactions.
"""

import pandas as pd
from datetime import date

def _to_dataframe(transactions):
    """
    Convert list of transaction dicts into a pandas DataFrame.
    Each transaction is expected to have: date, amount, merchant, category.
    """
    df = pd.DataFrame(transactions)
    # Ensure date column is datetime
    df["date"] = pd.to_datetime(df["date"])
    return df

def summarize_by_category(transactions):
    """
    Summarize spending by category.
    Returns a DataFrame with category and total amount.
    """
    df = _to_dataframe(transactions)
    summary = df.groupby("category")["amount"].sum().reset_index()
    summary = summary.sort_values(by="amount", ascending=False)
    return summary

def summarize_by_merchant(transactions):
    """
    Summarize spending by merchant.
    Returns a DataFrame with merchant and total amount.
    """
    df = _to_dataframe(transactions)
    summary = df.groupby("merchant")["amount"].sum().reset_index()
    summary = summary.sort_values(by="amount", ascending=False)
    return summary

def summarize_by_time(transactions, freq="M"):
    """
    Summarize spending by time period.
    freq: 'D' = daily, 'W' = weekly, 'M' = monthly
    Returns a DataFrame with period and total amount.
    """
    df = _to_dataframe(transactions)
    summary = df.groupby(pd.Grouper(key="date", freq=freq))["amount"].sum().reset_index()
    summary = summary.sort_values(by="date")
    return summary

def top_n_transactions(transactions, n=5):
    """
    Return the top n largest transactions.
    """
    df = _to_dataframe(transactions)
    return df.nlargest(n, "amount")

def total_spending_in_range(transactions, start_date, end_date):
    """
    Calculate total spending in a date range.
    start_date, end_date: datetime.date or str (YYYY-MM-DD)
    """
    df = _to_dataframe(transactions)
    mask = (df["date"].dt.date >= pd.to_datetime(start_date).date()) & \
           (df["date"].dt.date <= pd.to_datetime(end_date).date())
    total = df.loc[mask, "amount"].sum()
    return total
