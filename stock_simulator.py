import math
from numpy import random

rate_of_return = 0.07 # annual
stddev = 0.18 # annual
trading_days_in_year = 252
years = 5

"""
for i in range(trading_days_in_year):
    print(f"Stock price on day {i}: {stock_price}")
    drift_daily = rate_of_return / trading_days_in_year
    volatility_daily = stddev / math.sqrt(trading_days_in_year)
    randnorm = random.normal()
    stock_price = stock_price * math.exp(drift_daily + volatility_daily * randnorm)

print(f"Stock price at end: {stock_price}")
print(f"Rate of return: {(stock_price/starting_stock_price - 1)*100}%")
"""

def simulate(starting_stock_price):
    stock_price = starting_stock_price
    for y in range(years):
        for i in range(trading_days_in_year):
            drift_daily = rate_of_return / trading_days_in_year
            volatility_daily = stddev / math.sqrt(trading_days_in_year)
            randnorm = random.normal()
            stock_price = stock_price * math.exp(drift_daily + volatility_daily * randnorm)
    return stock_price

starting_stock_price = 1000
iterations = 1000
loss_count = 0
for i in range(iterations):
    end_stock_price = simulate(starting_stock_price)
    print(end_stock_price)
    if end_stock_price < starting_stock_price:
        loss_count += 1
print(f"Probability of losing money: {loss_count/iterations}")
