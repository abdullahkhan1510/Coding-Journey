def max_profit(prices):
    smallest = float("inf")
    maxprofit = 0
    for price in prices:
        if price < smallest:
            smallest = price
        profit = price-smallest
        if profit > maxprofit:
            maxprofit = profit
    return maxprofit
    

print(max_profit([7, 1, 5, 3, 6, 4]))