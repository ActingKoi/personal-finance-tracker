"""
visualize.py
Generates visual charts for spending data.
"""

import matplotlib.pyplot as plt
import pandas as pd

def plot_category_spending(transactions):
    """
    Plots total spending per category as a bar chart.
    """
    df = pd.DataFrame(transactions)
    summary = df.groupby('category')['amount'].sum().sort_values(ascending=False)
    
    plt.figure(figsize=(8, 5))
    plt.bar(summary.index, summary.values, color='skyblue')
    plt.xlabel('Category')
    plt.ylabel('Total Spending')
    plt.title('Spending by Category')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_merchant_spending(transactions):
    """
    Plots total spending per merchant as a bar chart.
    """
    df = pd.DataFrame(transactions)
    summary = df.groupby('merchant')['amount'].sum().sort_values(ascending=False)
    
    plt.figure(figsize=(8, 5))
    plt.bar(summary.index, summary.values, color='lightgreen')
    plt.xlabel('Merchant')
    plt.ylabel('Total Spending')
    plt.title('Spending by Merchant')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_daily_spending(transactions):
    """
    Plots total spending per day as a line chart.
    """
    df = pd.DataFrame(transactions)
    # Make sure 'date' column is datetime
    df['date'] = pd.to_datetime(df['date'])
    summary = df.groupby('date')['amount'].sum()
    
    plt.figure(figsize=(8, 5))
    plt.plot(summary.index, summary.values, marker='o', color='orange')
    plt.xlabel('Date')
    plt.ylabel('Total Spending')
    plt.title('Daily Spending Over Time')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_monthly_spending(transactions):
    """
    Plots total spending per month as a line chart.
    """
    df = pd.DataFrame(transactions)
    df['date'] = pd.to_datetime(df['date'])
    df['month'] = df['date'].dt.to_period('M')
    summary = df.groupby('month')['amount'].sum()
    
    plt.figure(figsize=(8, 5))
    plt.plot(summary.index.astype(str), summary.values, marker='o', color='purple')
    plt.xlabel('Month')
    plt.ylabel('Total Spending')
    plt.title('Monthly Spending')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_category_pie(transactions):
    """
    Optional: Pie chart showing spending distribution by category.
    """
    df = pd.DataFrame(transactions)
    summary = df.groupby('category')['amount'].sum()
    
    plt.figure(figsize=(7, 7))
    plt.pie(summary.values, labels=summary.index, autopct='%1.1f%%', startangle=140)
    plt.title('Spending Distribution by Category')
    plt.tight_layout()
    plt.show()