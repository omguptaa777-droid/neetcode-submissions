class Solution:
    def checkValidString(self, s: str) -> bool:
        n = len(s)

        left = []
        star = []

        for i,c in enumerate(s):
            if c == '(':
                left.append(i)
            elif c == '*':
                star.append(i)
            else:
                if left:
                    left.pop()
                elif star:
                    star.pop()
                else:
                    return False
        
        if len(left) > len(star):
            return False
        
        while left:
            leftIdx = left.pop()
            starIdx = star.pop()

            if leftIdx > starIdx:
                return False

        return True
        
