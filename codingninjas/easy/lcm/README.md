# Ninja And The LCM

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

# Ninja And The LCM
Easy
0/40
Average time to solve is 15m
Contributed by
Kamal
25 upvotes
Asked in companies
## Problem statement
Send feedback

Ninja has given two numbers ‘X’ and ‘Y’. He has to find the LCM of these two numbers.

LCM (Least Common Multiple) of two numbers is the smallest number that can be divisible by both numbers.

As you are his big brother. So help Ninja in calculating the LCM.

 **EXAMPLE:** ```
Input: 'X' = 2, ‘Y’=3

Output: "6"

As “6” is the smallest number that is divisible by both 2 and 3.

```
Detailed explanation (Input/output format, Notes, Images)
 **Constraints :** ```
1 <= 'T' <= 1000
1 <= ‘X’, ‘Y’ <= 10^9
Time Limit: 1 sec

```
##### Sample Input 1 :
```
2
2 7
6 8

```
##### Sample Output 1 :
```
14
24

```
##### Explanation Of Sample Input 1 :
```
In test case ‘1’, before 8 to 13, all numbers are not divided by both ‘2’ and ‘7’ both. So ‘14’ is the smallest number divisible by both ‘2’ and ‘7’. So LCM of ‘2’ and ‘7’ is ‘14’.
In test case ‘2’, ‘24’ is the smallest number divisible by both ‘6’ and ‘8’ so the answer is ‘24’.

```
##### Sample Input 2 :
```
2
8 8
6 24

```
##### Sample Output 2 :
```
8
24

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-17T13:27:08.063Z  

```py
def LCM(x: int, y: int) -> int:
   # Write your code here.
   a=x
   b=y
   while a>0 and b>0:
      if a>b:
         a=a%b
      else:
         b=b%a 
   if a==0:
      gcd=b
   else:
      gcd=a 
   return (x*y)//gcd
   pass
```

---

[View on Coding Ninjas](https://www.naukri.com/code360/problems/lcm_4604173?interviewProblemRedirection=true&search=lcm&leftPanelTabValue=SUBMISSION)