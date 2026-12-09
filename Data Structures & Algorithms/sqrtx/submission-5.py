class Solution:
    def mySqrt(self, x: int) -> int:
        l,h = 1, x

        while l <= h:
            m = l + (h - l) // 2
            val = m * m
            print(m, val)

            if val == x:
                return m

            elif val > x:
                h = m - 1
                other = (m - 1) * (m - 1)

                if other < x:
                    if x - other < val - x:
                        return m - 1

            else:
                other = (m + 1) * (m + 1)

                if other > x:
                    if x - val > other - x:
                        return m
                l = m + 1

        return 0