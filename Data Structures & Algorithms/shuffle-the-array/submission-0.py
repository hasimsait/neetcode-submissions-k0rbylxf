class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        t=nums[:n].copy()
        ct=0
        for i in range(1,2*n,2):
            nums[i]=nums[n+ct]
            ct+=1
        ct=0
        for i in range(0,2*n,2):
            nums[i]=t[ct]
            ct+=1
        return nums

