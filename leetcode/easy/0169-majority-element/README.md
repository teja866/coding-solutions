# Majority Element

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array `nums` of size `n`, return *the majority element*.

The majority element is the element that appears more than `⌊n / 2⌋` times. You may assume that the majority element always exists in the array.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [3,2,3]
Output: 3

```

 **Example 2:** 

```
Input: nums = [2,2,1,1,1,2,2]
Output: 2

```

 

 **Constraints:** 

- `n == nums.length`
- `1 <= n <= 5 * 104`
- `-109 <= nums[i] <= 109`
- The input is generated such that a majority element will exist in the array.

 

 **Follow-up:** Could you solve the problem in linear time and in `O(1)` space?

## Solution

**Language:** Python  
**Runtime:** 12 ms (beats 50.21%)  
**Memory:** 21.6 MB (beats 11.44%)  
**Submitted:** 2027-01-02T17:54:01.375Z  

```py
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        cnt=0
        el=0
        for num in nums:
            if cnt==0:
                el=num
                cnt+=1
            elif el==num:
                cnt+=1
            else:
                cnt-=1
        return el
        
```

---

[View on LeetCode](https://leetcode.com/problems/majority-element/)