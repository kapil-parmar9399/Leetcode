class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        seen={}
        for i in range(len(nums)):
            if nums[i] in seen:
                return nums[i]

            else:
                seen [nums[i]]=1    