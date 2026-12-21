class Solution:
    def trap(self, height: list[int]) -> int:
        l,r=0,len(height)-1
        lm,rm=height[l],height[r]
        b=0

        while l<r:
            if lm<rm:
                a=min(lm,rm)-height[l]
                
                l+=1

                lm=max(lm,height[l])

                b+=a
            else:
                c=min(lm,rm)-height[r]
                r-=1
                rm=max(rm,height[r])
                
                b+=c
        return b        
        
        