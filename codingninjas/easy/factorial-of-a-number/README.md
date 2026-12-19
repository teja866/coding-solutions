# Factorial of a Number

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

# Factorial of a Number
Easy
0/40
200 upvotes
Asked in companies
## Problem statement
Send feedback

Write a program to find the factorial of a number.

Factorial of n is:

n! = n *(n-1)* (n-2) *(n-3)....* 1

Output the factorial of 'n'. If it does not exist, output 'Error'.

Detailed explanation (Input/output format, Notes, Images)
 **Constraints:** ```
-10 <= n <= 12

```
 **Sample Input 1 :** ```
5

``` **Sample Output 1 :** ```
120

``` **Explanation of Sample Input 1:** ```
5!=5 *4* 3 *2* 1=120

``` **Sample Input 2 :** ```
0

``` **Sample Output 2 :** ```
1

``` **Explanation of Sample Input 2:** ```
Its a fact that 0!=1

``` **Sample Input 3 :** ```
-2

``` **Sample Output 3 :** ```
Error

``` **Explanation of Sample Input 3:** ```
It's a fact that we can't find the factorial of a negative number.

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-19T06:55:18.261Z  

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

[View on Coding Ninjas](https://www.naukri.com/code360/problems/factorial-of-a-number_1115779?interviewProblemRedirection=true&search=facto&leftPanelTabValue=SUBMISSION)