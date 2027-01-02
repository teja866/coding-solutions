class Solution:
    def scoresSum(self, nums: list[int]) -> int:
        ans=0
        for num in nums:
            freq={}
            for digit in str(num):
                if digit in freq:
                    freq[digit]+=1
                else:
                    freq[digit]=1
            for digit in freq:
                if freq[digit]>=2:
                    ans+=int(digit)*freq[digit]
        return ans