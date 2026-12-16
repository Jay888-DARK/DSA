class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n=len(nums)
        a=[1]*n
        pr=1
        for i in range(n):
            a[i]=pr
            pr*=nums[i]
        sf=1
        for i in range(n-1,-1,-1):
            a[i]*=sf
            sf*=nums[i]
        return a    
            






    