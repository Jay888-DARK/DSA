class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        a=Counter(nums).most_common()
        b=[]
        for i in range(k):
            b.append(a[i][0])
        return b    
            




        