class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        l, h = 0, num

        while l <= h:
            mid = l + ( h - l ) // 2
            val = mid * mid
            if val == num:
                return True
            elif val < num:
                l = mid + 1
            else:
                h = mid - 1

        return False