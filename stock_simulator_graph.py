import math
from numpy import random
from datetime import datetime, timedelta

start_date = datetime.strptime("2024-01-01", "%Y-%m-%d")

rate_of_return = 0.07 # annual
stddev = 0.18 # annual
trading_days_in_year = 365
years = 5

stock_price = 1000

dates = []
stock_prices = []

for i in range(trading_days_in_year):
    print(f"Stock price on day {i}: {stock_price}")
    drift_daily = rate_of_return / trading_days_in_year
    volatility_daily = stddev / math.sqrt(trading_days_in_year)
    randnorm = random.normal()
    stock_price = stock_price * math.exp(drift_daily + volatility_daily * randnorm)
    stock_prices.append(stock_price)
    dates.append(start_date + timedelta(days=i))

#print(dates)
#print(stock_prices)

import matplotlib.pyplot as plt

# Plot the data
plt.figure(figsize=(10, 6))
plt.plot(dates, stock_prices, marker='o', linestyle='-', label="Stock Price")

# Add labels, title, and legend
plt.xlabel("Date")
plt.ylabel("Stock Price")
plt.title("Stock Price Over Time")
plt.legend()

# Format the X-axis for better readability
plt.xticks(rotation=45)
plt.tight_layout()

# Show the graph
plt.show()