"""
plaid_client.py
Handles all interactions with the Plaid API.
Includes functions to:
- Authenticate with Plaid sandbox
- Fetch transactions
- Return transactions in a standard Python data structure (e.g., list of dicts)
"""

# 1. Import necessary libraries
# - import os for environment variables
# - import plaid (or requests if using direct API calls)
# - import dotenv to load .env variables


from plaid import Client
import os
from dotenv import load_dotenv

# 2. Load environment variables
# - Use dotenv to load PLAID_CLIENT_ID, PLAID_SECRET, PLAID_ENV

# Load variables from a .env file into environment
load_dotenv()

# Grab the variables from environment
PLAID_CLIENT_ID = os.getenv("PLAID_CLIENT_ID")
PLAID_SECRET = os.getenv("PLAID_SECRET")
PLAID_ENV = os.getenv("PLAID_ENV")

# (Optional) print to check they’re loaded
print("Client ID:", PLAID_CLIENT_ID)
print("Environment:", PLAID_ENV)

# 3. Initialize Plaid client
# - Use sandbox environment for testing
# - Example: client = Client(client_id=..., secret=..., environment="sandbox")

# 4. Define function fetch_transactions()
# Steps:
# - Use Plaid sandbox to get test transactions
# - Accept optional parameters: start_date, end_date
# - Call Plaid endpoint to get transactions
# - Return a list of transactions as dicts with fields: date, amount, merchant, category

# 5. Include error handling
# - Catch API errors and return a meaningful message
# - Log results or print for debugging

# Example function skeleton:
def fetch_transactions(start_date=None, end_date=None):
    """
    Fetch transactions from Plaid sandbox.
    Steps to implement:
    1. Connect to sandbox / create sandbox test item
    2. Call /transactions/get endpoint
    3. Process JSON response into list of dicts
    4. Return the list
    """
    pass  # Replace with your implementation