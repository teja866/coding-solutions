# Advanced GCD

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

# Advanced GCD
Easy
0/40
8 upvotes
Asked in company
## Problem statement
Send feedback

You are given two integers A and B, where A is a small integer and B can have at most 250 digits. Your task is to find GCD(A, B), where GCD is Greatest Common Divisor.

 **Follow Up :** ```
Can you solve the problem in logarithmic time and constant space complexity?

```
Detailed explanation (Input/output format, Notes, Images)
 **Constraints :** ```
1 <= T <= 100   
1 <= A <= 10^9 
1 <= B <= 10^250
Time Limit: 1sec

``` **Note:** ```
You do not need to print anything, it has already been taken care of. Just implement the given function.

```
##### Sample Input 1 :
```
2 
3 1
50 25

```
##### Sample Output 1 :
```
1
25

```
##### Explanation :
```
For the first test case, 
A = 3 and B = 1 
So GCD (3, 1) = 1

For the second test case
A = 50 and B = 25 
So GCD(50, 25) = 25

```
##### Sample Input 2 :
```
2
5 555555555555555555555555555555555555555
1 232222244444222223444222222422444444444424

```
##### Sample Output 2 :
```
5
1

```
##### Explanation :
```
For the first test case, 
A = 5 and B = 555555555555555555555555555555555555555
So GCD(A, B) = 5 since 5 is the largest number which divides both A and B.

For the second test case
A = 1 and B = 232222244444222223444222222422444444444424
So GCD(A, B) = 1 since GCD of any number with 1 is 1 itself.

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-17T13:15:50.775Z  

```py
import sys
sys.setrecursionlimit(10**7)
import math

def primeNumbersTillN(N):
    # Write your code here
    
    pass

    














#   taking input using fast I/O
def takeInput() :
    n = int(input().strip())
    return n

def printAns(ans):
    for i in ans:
        print(i, end = ' ')

#   main
n = takeInput()
ans = primeNumbersTillN(n)
printAns(ans)
```

---

[View on Coding Ninjas](https://www.naukri.com/code360/problems/advanced-gcd_1082145?interviewProblemRedirection=true&search=gcd&leftPanelTabValue=SUBMISSION)