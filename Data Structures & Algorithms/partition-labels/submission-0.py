class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        n = len(s)
        idxMap = {}
        for i,c in enumerate(s):
            idxMap[c] = i
        
        i = 0
        j = 0
        ans = []
        while j < n:
            j = idxMap[s[j]]
            k = i
            while k < j:
                j = max(j,idxMap[s[k]])
                k += 1
            ans.append(j-i+1)
            j += 1
            i = j
        
        return ans