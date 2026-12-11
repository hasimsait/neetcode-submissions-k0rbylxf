class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        r=prices.copy()
        s=[]
        for i, p in enumerate(prices):
            while s and prices[s[-1]]>=p:
                r[s.pop()]-=p
            s.append(i)
        return r
