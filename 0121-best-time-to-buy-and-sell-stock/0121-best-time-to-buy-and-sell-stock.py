class Solution:
    def maxProfit(self, prices: list[int]) -> int:

        min_price = prices[0]
        max_profit = 0

        for i in range(1, len(prices)):

            # 1. Calculate potential profit
            profit = prices[i] - min_price
        

            # 2. Update maximum profit
            max_profit = max(max_profit, profit)

            # 3. Update minimum price
            min_price = min(prices[i], min_price )


        return max_profit

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna