class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        n = len(senate)
        R = deque()
        D = deque()

        for i in range(len(senate)):
            if senate[i] == 'R':
                R.append(i)
            else:
                D.append(i)
        
        while R and D:
            idx1 = R.popleft()
            idx2 = D.popleft()

            if idx1 < idx2:
                R.append(idx1+n)
            else:
                D.append(idx2+n)
        
        return 'Radiant' if R else 'Dire'