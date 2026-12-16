class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        a=set(nums)
        l=0

        for n in a:
            if (n-1) not in a:
                le=1
                while (le+n) in a:
                    le+=1
                l=max(l,le)
        return l            