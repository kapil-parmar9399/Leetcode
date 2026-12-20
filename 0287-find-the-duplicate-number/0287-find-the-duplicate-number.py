class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        low=1
        high = len(nums) - 1

        while low < high:

            mid = (low + high) // 2

            count = 0

            for i in range(len(nums)):
                if nums[i] <= mid:
                    count += 1

            if count > mid:
                high = mid
            else:
                low = mid + 1

        return low  