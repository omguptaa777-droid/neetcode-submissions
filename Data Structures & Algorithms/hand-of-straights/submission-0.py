class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n = len(hand)
        if n % groupSize != 0:
            return False
        
        hand.sort()
        counter = Counter(hand)

        for val in hand:
            if counter[val]:
                for i in range(val,val+groupSize):
                    if not counter[i]:
                        return False
                    counter[i] -= 1
                    
        
        return True