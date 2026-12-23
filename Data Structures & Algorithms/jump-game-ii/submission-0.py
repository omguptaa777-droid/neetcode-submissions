class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        memo = {}
        def dfs(i):
            if i in memo:
                return memo[i]
            if i == n-1:
                return 0
            end = min(n,i+nums[i]+1)
            minJumps = n
            for j in range(i+1,end):
                minJumps = min(minJumps,1 + dfs(j))
            memo[i] = minJumps
            return memo[i]
        
        return dfs(0) 
            