class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        n = len(bills)

        if bills[0] != 5 : return False

        five = 1
        ten = 0

        for i in range(1,n):
            if bills[i] == 5:
                five += 1
            elif bills[i] == 10:
                if not five:
                    return False
                five -= 1
                ten += 1
            else:
                if ten:
                    ten -= 1
                    if not five:
                        return False
                    five -= 1
                else:
                    if five < 3:
                        return False
                    five -= 3
        return True