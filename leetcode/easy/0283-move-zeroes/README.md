# Move Zeroes

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer array `nums`, move all `0`'s to the end of it while maintaining the relative order of the non-zero elements.

 **Note** that you must do this in-place without making a copy of the array.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [0,1,0,3,12]
Output: [1,3,12,0,0]

```

 **Example 2:** 

```
Input: nums = [0]
Output: [0]

```

 

 **Constraints:** 

- `1 <= nums.length <= 104`
- `-231 <= nums[i] <= 231 - 1`

 

 **Follow up:** Could you minimize the total number of operations done?

## Solution

**Language:** Python  
**Runtime:** 5 ms (beats 50.52%)  
**Memory:** 21.1 MB (beats 21.01%)  
**Submitted:** 2026-12-30T14:19:41.283Z  

```py
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n=len(nums)
        j=-1
        for i in range(n):
            if nums[i]==0:
                j=i
                break
        
        if j==-1:
            return nums
        
        for i in range(j+1,n):
            if nums[i]!=0:
                nums[i],nums[j]=nums[j],nums[i]
                j+=1
        return nums
```

---

[View on LeetCode](https://leetcode.com/problems/move-zeroes/)