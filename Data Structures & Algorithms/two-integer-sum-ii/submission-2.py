class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        h = len(numbers) - 1

        while l < h:
            val = numbers[l] + numbers[h]
            if val == target:
                return [l + 1, h + 1]
            elif val > target:
                h -= 1
            else:
                l += 1

        return [-1,-1]