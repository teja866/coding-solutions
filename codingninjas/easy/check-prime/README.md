# Check Prime

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

# Check Prime
Easy
0/40
69 upvotes
## Problem statement
Send feedback

Given an integer, check if it is prime or not. Return True if the number is prime, otherwise False.

 **Note:** ```
No need to print anything; it has already been handled.

```
Detailed explanation (Input/output format, Notes, Images)
##### Sample Input 1 :
```
7

```
##### Sample Output 1 :
```
 True

```
##### Sample Input 2 :
```
15

```
##### Sample Output 2 :
```
 False

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-17T10:52:05.815Z  

```py
from typing import List

def printDivisors(n: int) -> List[int]:
    # Write your code here
    divisors=[]
    for i in range(1,int(n**0.5)+1):
        if n%i==0:
            divisors.append(i)
            if i!=n//i:
                divisors.append(n//i)
    divisors.sort()
    return divisors
    pass
```

---

[View on Coding Ninjas](https://www.naukri.com/code360/problems/check-prime_624674?interviewProblemRedirection=true&search=check%20pri&leftPanelTabValue=SUBMISSION)