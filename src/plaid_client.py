"""
plaid_client.py
Handles Plaid sandbox interactions:
- Creates a sandbox item
- Fetches transactions with automatic retry if product is not ready
"""

import os
import time
from datetime import date, timedelta
from dotenv import load_dotenv
from plaid.api import plaid_api
from plaid.model.sandbox_public_token_create_request import SandboxPublicTokenCreateRequest
from plaid.model.sandbox_public_token_create_request_options import SandboxPublicTokenCreateRequestOptions
from plaid.model.item_public_token_exchange_request import ItemPublicTokenExchangeRequest
from plaid.model.transactions_get_request import TransactionsGetRequest
from plaid.model.transactions_get_request_options import TransactionsGetRequestOptions
from plaid.model.products import Products
from plaid.configuration import Configuration
from plaid.api_client import ApiClient
from plaid.exceptions import ApiException

# -----------------------
# Load environment variables
# -----------------------
load_dotenv()
PLAID_CLIENT_ID = os.getenv("PLAID_CLIENT_ID")
PLAID_SECRET = os.getenv("PLAID_SECRET")
PLAID_ENV = os.getenv("PLAID_ENV", "sandbox")

print("PLAID_CLIENT_ID:", PLAID_CLIENT_ID)
print("PLAID_ENV:", PLAID_ENV)

HOSTS = {
    "sandbox": "https://sandbox.plaid.com",
    "development": "https://development.plaid.com",
    "production": "https://production.plaid.com"
}

configuration = Configuration(
    host=HOSTS.get(PLAID_ENV, "https://sandbox.plaid.com"),
    api_key={
        "clientId": PLAID_CLIENT_ID,
        "secret": PLAID_SECRET
    }
)

api_client = ApiClient(configuration)
client = plaid_api.PlaidApi(api_client)

# -----------------------
# Create sandbox item
# -----------------------
def create_sandbox_item():
    """
    Create a sandbox item and exchange for access token.
    Returns access_token (string)
    """
    try:
        request = SandboxPublicTokenCreateRequest(
            institution_id="ins_109508",  # Plaid Test Bank
            initial_products=[Products("transactions")],
            options=SandboxPublicTokenCreateRequestOptions()
        )
        response = client.sandbox_public_token_create(request)
        public_token = response.public_token

        # Exchange public token for access token
        exchange_request = ItemPublicTokenExchangeRequest(public_token=public_token)
        exchange_response = client.item_public_token_exchange(exchange_request)
        access_token = exchange_response.access_token
        print("✅ Sandbox access token created:", access_token)
        return access_token

    except ApiException as e:
        print(f"Plaid API error: {e}")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None

# -----------------------
# Fetch transactions with retry
# -----------------------
def fetch_transactions(access_token, start_date=None, end_date=None, max_retries=5, wait_seconds=2):
    """
    Fetch transactions from Plaid sandbox.

    Args:
        access_token (str): Sandbox access token
        start_date (date, optional): Python date object
        end_date (date, optional): Python date object
        max_retries (int): Number of times to retry if product not ready
        wait_seconds (int): Seconds to wait between retries

    Returns:
        List of dicts: date, amount, merchant, category
    """
    if not end_date:
        end_date = date.today()
    if not start_date:
        start_date = date.today() - timedelta(days=30)

    for attempt in range(max_retries):
        try:
            request = TransactionsGetRequest(
                access_token=access_token,
                start_date=start_date,
                end_date=end_date,
                options=TransactionsGetRequestOptions()
            )
            response = client.transactions_get(request)
            transactions = response['transactions']

            results = []
            for txn in transactions:
                results.append({
                    "date": txn.date,
                    "amount": txn.amount,
                    "merchant": txn.merchant_name or "N/A",
                    "category": " > ".join(txn.category) if txn.category else "Uncategorized"
                })
            return results

        except ApiException as e:
            # Check if error is PRODUCT_NOT_READY and retry
            if getattr(e, 'status', None) == 400 and "PRODUCT_NOT_READY" in str(e):
                print(f"Sandbox product not ready. Retry {attempt + 1}/{max_retries}...")
                time.sleep(wait_seconds)
            else:
                print(f"Plaid API error: {e}")
                return []
        except Exception as e:
            print(f"Unexpected error: {e}")
            return []

    print("⚠️ Max retries reached. Could not fetch transactions.")
    return []

# -----------------------
# Test code
# -----------------------
if __name__ == "__main__":
    token = create_sandbox_item()
    if not token:
        print("Could not create sandbox item. Exiting.")
        exit()

    print("\nFetching test transactions...\n")
    txns = fetch_transactions(token)
    for t in txns:
        print(t)
