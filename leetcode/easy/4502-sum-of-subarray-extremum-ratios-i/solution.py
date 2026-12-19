class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        total=0
        for i in range(len(nums)):
            mx=nums[i]
            mn=nums[i]
            for j in range(i,len(nums)):
                mx=max(mx,nums[j])
                mn=min(mn,nums[j])
                total+=mx/mn
        return total