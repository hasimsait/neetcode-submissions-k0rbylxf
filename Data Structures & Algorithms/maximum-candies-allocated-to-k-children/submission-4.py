class Solution:
    def maximumCandies(self, candies: List[int], k: int) -> int:
        candies.sort(reverse=True)
        l,r,s=0,max(candies),0
        while l<=r:
            m=(l+r)//2
            ct=k if m!=0 else 0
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
