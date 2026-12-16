# Swap Two Numbers

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

# Swap Two Numbers
Easy
0/40
Average time to solve is 10m
Contributed by
Shrey
1219 upvotes
Asked in companies
## Problem statement
Send feedback

You are given two numbers ***'a'** *and ***'b'*** as input.

You must swap the values of 'a' and 'b'.

 **For Example:** ```
Input: 
'a' = 8, 'b' = 5

Output:
5 8

Explanation:
Initially, the value of 'a' and 'b' is 8 and 5, respectively.

After swapping, the value of 'a' is 5, and the value of 'b' is 8.

```
Detailed explanation (Input/output format, Notes, Images)
##### Sample Input 1:
```
1 2 

```
##### Sample Output 1:
```
2 1

```
##### Explanation For Sample Input 1:
```
The output of the above test case is 2 1.

```
##### Sample Input 2:
```
5 6

```
##### Sample Output 2:
```
6 5

```
##### Explanation For Sample Input 2:
```
The output of the above test case is 6 5.

```
##### Constraints:
```
-10^5 <= 'a', 'b' <= 10 ^ 5

Time Limit: 1 sec

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-16T07:54:17.059Z  

```py
from typing import List

def swapNumber(a:list,  b: list) -> None:
    # write your code here
    temp=a
    a=b
    b=temp
    return [a,b]
```

---

[View on Coding Ninjas](https://www.naukri.com/code360/problems/swap-two-numbers_1112577?interviewProblemRedirection=true&leftPanelTabValue=SUBMISSION)