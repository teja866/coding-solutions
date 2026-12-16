# Print all Divisors of a number

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

# Print all Divisors of a number
Easy
0/40
Average time to solve is 15m
Contributed by
Tushar
509 upvotes
Asked in companies
## Problem statement
Send feedback

Given an integer ‘N’, your task is to write a program that returns all the divisors of ‘N’ in ascending order.

 **For example:** ```
'N' = 5.
The divisors of 5 are 1, 5.

```
Detailed explanation (Input/output format, Notes, Images)
##### Sample Input 1 :
```
10

```
##### Sample Output 1 :
```
1 2 5 10

```
##### Explanation of Sample Input 1:
```
The divisors of 10 are 1,2,5,10.

```
##### Sample Input 2 :
```
6

```
##### Sample Output 2 :
```
1 2 3 6

```
##### Explanation of Sample Input 2:
```
The divisors of 6 are 1, 2, 3, and 6.

```
##### Constraints :
```
1 <= 'N' <= 10^5 

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-16T15:24:21.976Z  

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

[View on Coding Ninjas](https://www.naukri.com/code360/problems/print-all-divisors-of-a-number_1164188?interviewProblemRedirection=true&search=print%20&leftPanelTabValue=SUBMISSION)