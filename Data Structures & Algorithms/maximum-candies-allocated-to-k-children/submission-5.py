class Solution:
    def maximumCandies(self, candies: List[int], k: int) -> int:
        l,r,s,sc=1,max(candies),0,sum(candies)
        while l<=r:
            m=(l+r)//2
            if m*k>sc:
                r=m-1
            else:
                ct=k
                i=0
                while ct>0 and i<len(candies):
                    ct-=candies[i]//m
                    i+=1
                if ct<=0:
                    s=m
                    l=m+1
                else:
                    r=m-1
        return s
