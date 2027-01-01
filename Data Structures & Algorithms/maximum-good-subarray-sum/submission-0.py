class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        r=float('-inf')
        c=0
        s=defaultdict(lambda: float('inf'))
        for x in nums:
            for t in [x-k,x+k]:
                if t in s:
                    r=max(r,c+x-s[t])
            s[x]=min(s[x],c)
            c+=x
        return 0 if r==float('-inf') else r
