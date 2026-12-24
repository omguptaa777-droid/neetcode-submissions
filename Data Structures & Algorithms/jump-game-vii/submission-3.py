class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        n = len(s)
        
        if s[-1] == '1':
            return False
        
        q = deque()
        q.append(0)
        farthest = 0

        while q:
            i = q.popleft()
            start = max(i+minJump,farthest+1)
            for j in range(start,min(i+maxJump+1,n)):
                if j == n-1:
                    return True
                if s[j] == '0':
                    q.append(j)
            farthest = i+maxJump
        
        return False