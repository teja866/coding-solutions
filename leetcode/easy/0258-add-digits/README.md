# Add Digits

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer `num`, repeatedly add all its digits until the result has only one digit, and return it.

 

Original
Python3
 **Example 1:** 

```
Input: num = 38
Output: 2
Explanation: The process is
38 --> 3 + 8 --> 11
11 --> 1 + 1 --> 2 
Since 2 has only one digit, return it.

```

 **Example 2:** 

```
Input: num = 0
Output: 0

```

 

 **Constraints:** 

- `0 <= num <= 231 - 1`

 

 **Follow up:** Could you do it without any loop/recursion in `O(1)` runtime?

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.6 MB (beats 7.02%)  
**Submitted:** 2027-01-02T18:14:06.823Z  

```py
class Solution:
    def addDigits(self, num: int) -> int:
        while num>=10:
            total=0
            while num>0:
                digit=num%10
                total+=digit
                num//=10
            num=total
        return num
```

---

[View on LeetCode](https://leetcode.com/problems/add-digits/)