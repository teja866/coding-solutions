class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n=len(nums)
        sum1=0
        for i in range(n):
            mn=nums[i]
            mx=nums[i]
            for j in range(i,n):
                mn=min(mn,nums[j])
                mx=max(mx,nums[j])

                sum1+=mx-mn
        return sum1
                