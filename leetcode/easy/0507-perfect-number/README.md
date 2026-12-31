# Perfect Number

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

A **perfect number** is a **positive integer** that is equal to the sum of its **positive divisors**, excluding the number itself. A **divisor** of an integer `x` is an integer that can divide `x` evenly.

Given an integer `n`, return `true` *if* `n` *is a perfect number, otherwise return* `false`.

 

Original
Python3
 **Example 1:** 

```
Input: num = 28
Output: true
Explanation: 28 = 1 + 2 + 4 + 7 + 14
1, 2, 4, 7, and 14 are all divisors of 28.

```

 **Example 2:** 

```
Input: num = 7
Output: false

```

 

 **Constraints:** 

- `1 <= num <= 108`

## Solution

**Language:** Python  
**Runtime:** 3 ms (beats 92.67%)  
**Memory:** 19.6 MB (beats 21.70%)  
**Submitted:** 2026-12-31T04:43:27.663Z  

```py
import math
class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        if num<=0:
            return False
        else:
            total=0
            for i in range(1,int(math.sqrt(num))+1):
                if num%i==0:
                    total+=i
                    if i*i!=num:
                        total+=num//i
            return total-num==num
```

---

[View on LeetCode](https://leetcode.com/problems/perfect-number/)