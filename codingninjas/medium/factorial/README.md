# Factorial of a Number

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

# Factorial of a Number
Moderate
0/80
Average time to solve is 25m
72 upvotes
Asked in companies
## Problem statement
Send feedback

You are given an integer ‘N’. You have to print the value of Factorial of ‘N’. The Factorial of a number ‘N’ is defined as the product of all numbers from 1 to ‘N’.

 **For Example:** ```
Consider if ‘N’ = 4, the Factorial of 4 will be the product of all numbers from 1 to 4, which is 1 *2* 3 * 4 = 24. Hence, the answer is 24.

```
Detailed explanation (Input/output format, Notes, Images)
 **Constraints:** ```
1 <= T <= 10
1 <= N <= 100

Time limit: 1 sec

```
 **Sample Input 1:** ```
2
4
3

``` **Sample Output 1:** ```
24
6

``` **Explanation of sample input 1:** ```
For the first test case, 
The Factorial of 4 is the product of all numbers from 1 to 4, which is 1 *2* 3 * 4 = 24. Hence, the answer is 24.

For the second test case,
The Factorial of 3 is the product of all numbers from 1 to 3, which is 1 *2* 3 = 6. Hence, the answer is 6.

``` **Sample Input 2:** ```
2
8
11

``` **Sample Output 2:** ```
40320
39916800

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-19T06:57:36.236Z  

```py
#Your code goes here
def factorail(n):
    if n==0:
        return 1
    return n*factorail(n-1)

n=int(input())
if n<0:
    print("Error")
else:
    a=factorail(n)
    print(a)
```

---

[View on Coding Ninjas](https://www.naukri.com/code360/problems/factorial_975273?interviewProblemRedirection=true&search=fact&leftPanelTabValue=SUBMISSION)