# Valid Palindrome

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

A phrase is a **palindrome** if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.

Given a string `s`, return `true` *if it is a **palindrome**, or* `false` *otherwise*.

 

Original
Python3
 **Example 1:** 

```
Input: s = "A man, a plan, a canal: Panama"
Output: true
Explanation: "amanaplanacanalpanama" is a palindrome.

```

 **Example 2:** 

```
Input: s = "race a car"
Output: false
Explanation: "raceacar" is not a palindrome.

```

 **Example 3:** 

```
Input: s = " "
Output: true
Explanation: s is an empty string "" after removing non-alphanumeric characters.
Since an empty string reads the same forward and backward, it is a palindrome.

```

 

 **Constraints:** 

- `1 <= s.length <= 2 * 105`
- `s` consists only of printable ASCII characters.

## Solution

**Language:** Python  
**Runtime:** 13 ms (beats 12.40%)  
**Memory:** 19.3 MB (beats 95.01%)  
**Submitted:** 2026-12-19T14:59:44.076Z  

```py
class Solution:
    def isPalindrome(self, s: str) -> bool:
        temp=""
        for ch in s:
            if ch.isalnum():
                temp+=ch.lower()
        n=len(temp)
        left=0
        right=n-1
        while left<right:
            if temp[left]!=temp[right]:
                return False
            left+=1
            right-=1
        return True
```

---

[View on LeetCode](https://leetcode.com/problems/valid-palindrome/)