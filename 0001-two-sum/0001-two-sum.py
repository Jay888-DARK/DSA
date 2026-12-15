class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            c=target-nums[i]
            if c in nums and nums.index(c) != i :
                return [i,nums.index(c)]



        