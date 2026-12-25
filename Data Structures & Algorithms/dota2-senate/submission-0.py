class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        counter = Counter(senate)

        q = deque()
        r = d = 0
        
        for party in senate:
            q.append(party)

        while len(q) != 1:
            party = q.popleft()
            if party == 'R':
                if d == 0:
                    q.append(party)
                    r += 1
                else:
                    d -= 1
                    counter['R'] -= 1
                    if not counter[party]:
                        return 'Dire'
            else:
                if r == 0:
                    q.append(party)
                    d += 1
                else:
                    r -= 1
                    counter['D'] -= 1
                    if not counter[party]:
                        return 'Radiant'
            

        return "Radiant" if q.popleft() == 'R' else 'Dire'
        