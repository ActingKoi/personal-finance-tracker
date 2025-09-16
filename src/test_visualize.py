# test_visualize.py
from visualize import plot_category_spending, plot_daily_spending, plot_category_pie
from datetime import date

# Sample transactions
transactions = [
    {'date': date(2025, 9, 1), 'amount': 50.0, 'merchant': 'Starbucks', 'category': 'Food & Drink'},
    {'date': date(2025, 9, 1), 'amount': 20.0, 'merchant': 'Subway', 'category': 'Food & Drink'},
    {'date': date(2025, 9, 2), 'amount': 100.0, 'merchant': 'Amazon', 'category': 'Shopping'},
    {'date': date(2025, 9, 3), 'amount': 200.0, 'merchant': 'BestBuy', 'category': 'Shopping'},
    {'date': date(2025, 9, 3), 'amount': 45.0, 'merchant': 'Uber', 'category': 'Transport'},
    {'date': date(2025, 9, 4), 'amount': 10.0, 'merchant': 'Starbucks', 'category': 'Food & Drink'}
]

# Test category bar chart
plot_category_spending(transactions)

# Test daily spending line chart
plot_daily_spending(transactions)

# Test category pie chart
plot_category_pie(transactions)
