class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        res = [0] * len(code)
        if k == 0 :
            return res

        for i, val in enumerate(code):
            for j in range(1, abs(k) + 1):
                if k > 0:
                    res[(i - j) % len(code)] += val
                else:
                    res[(i + j) % len(code)] += val

        return res


        