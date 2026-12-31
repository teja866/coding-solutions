# Search Insert Position

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a sorted array of distinct integers and a target value, return the index if the target is found. If not, return the index where it would be if it were inserted in order.

You must write an algorithm with `O(log n)` runtime complexity.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [1,3,5,6], target = 5
Output: 2

```

 **Example 2:** 

```
Input: nums = [1,3,5,6], target = 2
Output: 1

```

 **Example 3:** 

```
Input: nums = [1,3,5,6], target = 7
Output: 4

```

 

 **Constraints:** 

- `1 <= nums.length <= 104`
- `-104 <= nums[i] <= 104`
- `nums` contains **distinct** values sorted in **ascending** order.
- `-104 <= target <= 104`

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 20.1 MB (beats 12.79%)  
**Submitted:** 2026-12-31T04:58:16.193Z  

```py
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        n=len(nums)
        p1=0
        p2=n-1
        while p1<=p2:
            mid=(p1+p2)//2
            if nums[mid]==target:
                return mid
            elif nums[mid]<target:
                p1=mid+1
            else:
                p2=mid-1
        return p1

```

---

[View on LeetCode](https://leetcode.com/problems/search-insert-position/)