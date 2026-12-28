# Strong Password Checker II

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

A password is said to be **strong** if it satisfies all the following criteria:

- It has at least `8` characters.
- It contains at least **one lowercase** letter.
- It contains at least **one uppercase** letter.
- It contains at least **one digit**.
- It contains at least **one special character**. The special characters are the characters in the following string: `"!@#$%^&*()-+"`.
- It does **not** contain `2` of the same character in adjacent positions (i.e., `"aab"` violates this condition, but `"aba"` does not).

Given a string `password`, return `true` *if it is a **strong** password*. Otherwise, return `false`.

 

Original
Python3
 **Example 1:** 

```
Input: password = "IloveLe3tcode!"
Output: true
Explanation: The password meets all the requirements. Therefore, we return true.

```

 **Example 2:** 

```
Input: password = "Me+You--IsMyDream"
Output: false
Explanation: The password does not contain a digit and also contains 2 of the same character in adjacent positions. Therefore, we return false.

```

 **Example 3:** 

```
Input: password = "1aB!"
Output: false
Explanation: The password does not meet the length requirement. Therefore, we return false.
```

 

 **Constraints:** 

- `1 <= password.length <= 100`
- `password` consists of letters, digits, and special characters: `"!@#$%^&*()-+"`.

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.3 MB (beats 18.51%)  
**Submitted:** 2026-12-28T01:16:37.343Z  

```py
class Solution:
    def strongPasswordCheckerII(self, password: str) -> bool:
        if len(password)<8:
            return False

        lw,up,di,sp=0,0,0,0

        for i in range(len(password)):
            ch=ord(password[i])

            if ch>=97 and ch<=122:
                lw=1
            elif ch>=65 and ch<=90:
                up=1
            elif ch>=48 and ch<=57:
                di=1
            elif password[i] in "!@#$%^&*()-+":
                sp=1
            
            if i>0 and password[i]==password[i-1]:
                return False

        if lw==1 and up==1 and di==1 and sp==1:
            return True
        return False
```

---

[View on LeetCode](https://leetcode.com/problems/strong-password-checker-ii/)