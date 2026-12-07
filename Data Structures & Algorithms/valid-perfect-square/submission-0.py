class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        square = 1
        cur = 1
        while square < num:
            square = cur * cur
            cur += 1
        if square == num:
            return True
        else:
            return False
        