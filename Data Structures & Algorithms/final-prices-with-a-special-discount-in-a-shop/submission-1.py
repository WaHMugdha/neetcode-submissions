class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        ans = prices.copy()
        # for i in range(len(prices)):
        #     for j in range(i+1, len(prices)):
        #         if prices[j]<=prices[i]:
        #             ans[i] -= prices[j]
        #             break
        stack = []
        for i, p in  enumerate(prices):
            while stack and prices[stack[-1]] >= p:
                prev = stack.pop()
                ans[prev] -= p
            stack.append(i)
        return ans
