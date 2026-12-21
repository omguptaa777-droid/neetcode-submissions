class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)
        maxsum = cursum = nums[0]

        for i in range(1,n):
            cursum = max(cursum+nums[i],nums[i])
            maxsum = max(maxsum,cursum)
            
        return max(maxsum,cursum)

