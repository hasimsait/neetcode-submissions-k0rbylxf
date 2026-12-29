class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
        c={}
        dg=0
        for i,n in enumerate(nums):
            if n not in c:
                c[n]=(0,i,i)
            c[n]=(c[n][0]+1,c[n][1],i)
            dg=max(c[n][0],dg)
        md=float('inf')
        for n in c:
            if c[n][0]==dg:
                md=min(md,c[n][2]-c[n][1])
        return md+1
