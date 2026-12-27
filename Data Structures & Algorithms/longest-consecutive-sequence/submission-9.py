class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s=set(nums)
        cnt=0
        for n in s:
            if n-1 not in s:
                c=1
                while c+n in s:
                    c+=1
                cnt=max(cnt,c)

        
        return cnt