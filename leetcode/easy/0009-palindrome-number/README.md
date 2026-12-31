# Palindrome Number

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer `x`, return `true` if `x` is a **palindrome**, and `false` otherwise.

 

Original
Python3
 **Example 1:** 

```
Input: x = 121
Output: true
Explanation: 121 reads as 121 from left to right and from right to left.

```

 **Example 2:** 

```
Input: x = -121
Output: false
Explanation: From left to right, it reads -121. From right to left, it becomes 121-. Therefore it is not a palindrome.

```

 **Example 3:** 

```
Input: x = 10
Output: false
Explanation: Reads 01 from right to left. Therefore it is not a palindrome.

```

 

 **Constraints:** 

- `-231 <= x <= 231 - 1`

 

 **Follow up:** Could you solve it without converting the integer to a string?

## Solution

**Language:** Python  
**Runtime:** 21 ms (beats 14.02%)  
**Memory:** 19.7 MB (beats 5.47%)  
**Submitted:** 2026-12-31T04:21:56.538Z  

```py
class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x<0:
            return False
        else:
            temp=x
            rev=0
            while x>0:
                digit=x%10
                rev=rev*10+digit
                x//=10
            return temp==rev

```

---

[View on LeetCode](https://leetcode.com/problems/palindrome-number/)