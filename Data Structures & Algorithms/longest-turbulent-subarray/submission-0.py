class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        n = len(arr)
        memo = {}
        def dfs(i,sign):
            if i == n-1 or arr[i] == arr[i+1]:
                return 1
            
            if (i,sign) in memo:
                return memo[(i,sign)]
            

            oppo_sign = 1 if arr[i] > arr[i+1] else 0

            memo[(i,sign)] = 1 if sign == oppo_sign else 1 + dfs(i+1,oppo_sign)

            
            return memo[(i,sign)]
        maxLen = 1
        for i in range(n):
            maxLen = max(maxLen,dfs(i,1),dfs(i,0))

        return maxLen