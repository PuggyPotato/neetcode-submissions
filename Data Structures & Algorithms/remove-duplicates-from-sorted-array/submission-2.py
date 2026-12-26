class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l = 0
        seen = set()

        for v in nums:
            if v not in seen:
                nums[l] = v
                l += 1
            seen.add(v)
        
        return len(seen)