class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d={}
        for i in range(len(nums)):
            if nums[i] in d:
                d[nums[i]].append(i)
            else:
                d[nums[i]]=[i]
        print(d)
        ans=[]
        for i in range(len(nums)):
            ans.append(i)
            diff=target-nums[i]
            if diff in d:
                if diff==nums[i]:
                    if len(d[diff])>1:
                        print(d[diff])
                        ans=[d[diff][0],d[diff][1]]
                    else:
                        ans=[]
                        continue
                else:
                    ans.append(d[diff][0])
                break
            ans=[]
        return ans

                        