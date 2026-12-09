class Solution:
    def mySqrt(self, x: int) -> int:
        if x < 2:
            return x

        l,h = 1, x // 2

        while l <= h:
            m = l + (h - l) // 2
            val = m * m

            if val == x:
                return m
            elif val > x:
                h = m - 1
            else:
                l = m + 1

        return h