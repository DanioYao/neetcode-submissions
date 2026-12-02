class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best_profit = 0
        for buy_day in range(len(prices)):
            sell_day = buy_day + 1
            while sell_day < len(prices):
                profit = prices[sell_day] - prices[buy_day]
                if profit > best_profit:
                    best_profit = profit
                    sell_day += 1
                else:
                    sell_day += 1
        return best_profit
