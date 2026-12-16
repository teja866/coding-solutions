# Reverse of a number

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

# Reverse of a number
Easy
0/40
59 upvotes
Asked in companies
## Problem statement
Send feedback

Write a program to generate the reverse of a given number N. Print the corresponding reverse number.

Note : If a number has trailing zeros, then its reverse will not include them. For e.g., reverse of 10400 will be 401 instead of 00401.

Detailed explanation (Input/output format, Notes, Images)
 **Constraints:** ```
0 <= N < 10^8

```
##### Sample Input 1 :
```
1234

```
##### Sample Output 1 :
```
4321

```
##### Sample Input 2 :
```
1980

```
##### Sample Output 2 :
```
891

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-16T13:16:55.071Z  

```py
#Write Your Code Here
n=int(input())

rev=0
while n>0:
    last=n%10
    n=n//10
    rev=(rev*10)+last 
print(rev)
```

---

[View on Coding Ninjas](https://www.naukri.com/code360/problems/reverse-of-a-number_624652?interviewProblemRedirection=true&search=reverse%20of%20&leftPanelTabValue=SUBMISSION)