class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d=defaultdict(list)
        for s in strs:
            st=tuple(sorted(s))
            d[st].append(s)
    
        return list(d.values())
        