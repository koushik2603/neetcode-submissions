class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxp = 0
        minprices = prices[0]

        # for i in range(len(prices)):
        #     minprices = min(minprices,prices[i])
        #     profit = prices[i]-minprices
        #     maxp = max(maxp,profit)
        # return maxp
        for sell in prices:
            maxp = max(maxp,sell-minprices)
            minprices = min(minprices,sell)
        return maxp