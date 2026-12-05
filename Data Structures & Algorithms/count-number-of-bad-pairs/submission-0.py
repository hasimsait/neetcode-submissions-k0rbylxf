class Solution:
    def countBadPairs(self, nums: List[int]) -> int:
        n=len(nums)
        for i in range(n):
            nums[i]-=i
        nums.sort()
        
        total_pairs = n * (n - 1) // 2
        good_pairs = 0
        streak = 1
        
        for i in range(1, n):
            if nums[i] == nums[i - 1]:
                streak += 1
            else:
                good_pairs += streak * (streak - 1) // 2
                streak = 1
                
        good_pairs += streak * (streak - 1) // 2
        return total_pairs - good_pairs
