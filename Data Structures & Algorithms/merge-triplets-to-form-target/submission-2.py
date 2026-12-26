class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        n = len(triplets)
        good = set()
        
        for triplet in triplets:
            a, b, c = triplet[0], triplet[1], triplet[2]
            if a > target[0] or b > target[1] or c > target[2]:
                continue
            if a == target[0]:
                good.add(0)
            if b == target[1]:
                good.add(1)
            if c == target[2]:
                good.add(2)

            if len(good) == 3:
                return True
        
        return False
        
        