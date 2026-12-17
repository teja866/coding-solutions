# Check Prime

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

# Check Prime
Easy
0/40
Average time to solve is 14m
Contributed by
Sarthak
258 upvotes
## Problem statement
Send feedback

A prime number is a positive integer that is divisible by exactly 2 integers, 1 and the number itself.

You are given a number ***'n'** *.

Find out whether 'n' is prime or not.

 **Example :** ```
Input: 'n' = 5

Output: YES

Explanation: 5 is only divisible by 1 and 5. 2, 3 and 4 do not divide 5.

```
Detailed explanation (Input/output format, Notes, Images)
##### Sample Input 1:
```
5

```

##### Sample Output 1:
```
YES

```

##### Explanation of sample input 1 :
```
5 is only divisible by 1 and 5. 2, 3 and 4 do not divide 5.

```

##### Sample Input 2:
```
6

```

##### Sample Output 2:
```
NO

```

##### Explanation of sample input 2 :
```
6 is divisible by 1, 2, 3, and 6. Therefore it is not a prime number.
Numbers having more than two factors are known as composite numbers.

```

##### Sample Input 3:
```
1

```

##### Sample Output 3:
```
NO

```

##### Explanation of sample input 3 :
```
1 is divisible only by 1, having only one factor. Therefore it is not a prime number.
1 is neither a prime nor a composite number.

```

##### Expected time complexity :
```
The expected time complexity is O(sqrt('n')).

```

##### Constraints :
```
1 <= 'n' <= 10 ^ 9

Time limit: 1 second

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-17T10:49:58.003Z  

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

[View on Coding Ninjas](https://www.naukri.com/code360/problems/check-prime_11302365?interviewProblemRedirection=true&search=check%20pri&leftPanelTabValue=SUBMISSION)