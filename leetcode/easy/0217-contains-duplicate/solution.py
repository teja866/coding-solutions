class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen=set()
        duplicates=set()
        cnt=0
        for i in nums:
            if i not in seen:
                seen.add(i)
            else:
                duplicates.add(i)
                cnt+=1
        if cnt>0:
            return True
        else:
            return False 
                  