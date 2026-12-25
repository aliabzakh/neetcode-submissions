class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest = float('inf')
        profit = 0

        if(len(prices) == 1):
            return 0; 

        for i in prices:
            if (i < lowest):
                lowest = i
            elif(i - lowest > profit):
                profit = i - lowest

        return profit 
