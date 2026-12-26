class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter,defaultdict
        d=Counter(nums)
        fw=defaultdict(list)
        s=set()
        for kk,v in d.items():
            fw[v].append(kk)
            s.add(v)
        l=sorted(list(s))
        print(l)
        ans=[]
        x=k
        print(fw)
        for i in range(len(s)-1,-1,-1):
            n=len(fw[l[i]])
            while n and k:
                n-=1
                k-=1
                ans.append(fw[l[i]][n])
            
        return ans