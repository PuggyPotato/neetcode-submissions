class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        l, h = 0, len(nums) - 1
        res = [-1, -1]
        while l <= h:
            mid = l + ( h - l) // 2

            if nums[mid] > target:
                h = mid - 1
            elif nums[mid] < target:
                l = mid + 1
            else:
                if mid == 0 or nums[mid - 1] != nums[mid]:
                    res[0] = mid
                    break
                else:
                    h = mid - 1

        l, h = 0, len(nums) - 1
        while l <= h:
            mid = l + ( h - l) // 2

            if nums[mid] > target:
                h = mid - 1
            elif nums[mid] < target:
                l = mid + 1
            else:
                if mid == len(nums) - 1 or nums[mid + 1] != nums[mid]:
                    res[1] = mid
                    break
                else:
                    l = mid + 1

        return res

        