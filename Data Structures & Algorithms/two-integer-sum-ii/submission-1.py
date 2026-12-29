class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l,r=0,len(numbers)-1
        while l<r:
            s=numbers[l]+numbers[r]
            if s==target:
                break
            if s>target and r>l:
                r-=1
            elif s<target and l<r:
                l+=1

        return [l+1,r+1]