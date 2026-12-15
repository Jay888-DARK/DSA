class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        a=defaultdict(list)
        for s in strs:
            sort="".join(sorted(s))
            a[sort].append(s)
        return list(a.values())    
