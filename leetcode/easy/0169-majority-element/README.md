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
**Runtime:** 24 ms (beats 19.22%)  
**Memory:** 21.7 MB (beats 11.44%)  
**Submitted:** 2027-01-02T17:51:21.904Z  

```py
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
        
        cnt1=0
        for i in range(n):
            if el==nums[i]:
                cnt1+=1
        
        if cnt1>n//2:
            return el
        
        return -1

```

---

[View on LeetCode](https://leetcode.com/problems/majority-element/)