class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        memo = {}
        def dfs(i):
            if i in memo:
                return memo[i]
            if i == n-1:
                return True
            if nums[i] == 0:
                return False
            
            end = min(n,nums[i]+i+1)
            for j in range(i+1,end):
                if dfs(j):
                    memo[i] = True
                    return True
            memo[i] = False
            return memo[i]
        
        return dfs(0)
