class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n=len(nums)
        cnt=0
        el=0
        for i in range(n):
            if cnt==0:
                el=nums[i]
                cnt+=1
            elif el==nums[i]:
                cnt+=1
            else:
                cnt-=1
        return el
        