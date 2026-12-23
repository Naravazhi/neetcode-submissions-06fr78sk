# class Solution:
#     def maxProfit(self, prices: List[int]) -> int:
      

class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        min_value = float("inf")
        max_profit = 0

        for price in prices:
            curr_profit = price - min_value 
            max_profit = max(max_profit, curr_profit)
            min_value = min(min_value,price)

        return max_profit



