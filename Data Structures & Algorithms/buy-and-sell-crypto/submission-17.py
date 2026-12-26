class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maximum=0
        minimum=prices[0]

        for i in prices:
            maximum=max(maximum,i-minimum)
            minimum=min(minimum,i)
        return maximum
            