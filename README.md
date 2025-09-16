# personal-finance-tracker
A Python application that fetches, stores, analyzes, and visualizes financial transactions using the Plaid API. Provides insights into spending patterns across categories, merchants, and time periods.

Fetch and store transactions from financial accounts using Plaid API (sandbox supported).

Summarize spending by category, merchant, and time (daily, weekly, monthly).

Generate visual charts for clearer insights into spending trends.

Filter transactions by date range and view top spending transactions.

# Installation & Setup
git clone https://github.com/yourusername/personal-finance-tracker.git
cd personal-finance-tracker/src

pip install -r requirements.txt

Create a .env file in src/ with Plaid sandbox credentials:
PLAID_CLIENT_ID=your_sandbox_client_id
PLAID_SECRET=your_sandbox_secret
PLAID_ENV=sandbox

# File Overview

plaid_client.py – Fetches transactions from Plaid API

storage.py – Stores, deduplicates, and loads transactions

analysis.py – Summarizes spending by category, merchant, and time

visualize.py – Generates charts for insights

test_storage.py – Tests storage functionality
