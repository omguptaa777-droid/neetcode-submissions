class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        n = len(nums)
        
        right_max = [0] * n
        right_max[-1] = nums[-1]
        suffsum = nums[-1]
        for i in range(n-2,-1,-1):
            suffsum += nums[i]
            right_max[i] = max(right_max[i+1],suffsum)
         
        cursum = 0
        maxsum = nums[0]
        prefixsum = 0

        for i in range(n):
            cursum = max(cursum+nums[i],nums[i])
            maxsum = max(maxsum,cursum)
            prefixsum += nums[i]

            if i+1 < n:
                maxsum = max(maxsum,prefixsum+right_max[i+1])


        return maxsum