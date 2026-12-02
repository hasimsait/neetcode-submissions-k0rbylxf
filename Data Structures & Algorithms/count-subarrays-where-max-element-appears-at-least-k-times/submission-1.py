class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        m,ct,l,res=max(nums),0,0,0
        for r in range(len(nums)):
            if nums[r]==m:
                ct+=1
            while ct>k or (l<=r and ct==k and nums[l]!=m):
                if nums[l]==m:
                    ct-=1
                l+=1
            if ct==k:
                res+=l+1
        return res
