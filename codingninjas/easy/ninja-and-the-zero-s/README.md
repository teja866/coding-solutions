# Move Zero's to End

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

# Move Zero's to End
Easy
0/40
Average time to solve is 15m
Contributed by
Omkar
312 upvotes
## Problem statement
Send feedback

Given an array ***'arr'** *of ***'n'*** non-negative integers, your task is to move all the zeros to the end of the array while keeping the non-zero elements at the start of the array in their original order. Return the modified array.

 **Example :** ```
Input: ‘n’ = 5, ‘arr’ = [1, 2, 0, 0, 2, 3]
Output: [1, 2, 2, 3, 0, 0]

Explanation: Moved all the 0’s to the end of an array, and the rest of the elements retain the order at the start.

```
Detailed explanation (Input/output format, Notes, Images)
##### Sample input 1:
```
4
0 0 0 1 

```
##### Sample output 1:
```
1 0 0 0 

```
##### Explanation of sample input 1:
```
Output: [1, 0, 0, 0]

We move all the 0’s to the end of an array, and the rest of the elements retained the order at the start.

```
##### Sample input 2:
```
5
4 0 3 2 5 

```
##### Sample output 2:
```
4 3 2 5 0 

```
##### Explanation of sample input 2:
```
Output: [4, 3, 2, 5, 0]

we move all the 0’s to the end of an array, and the rest of the elements retained the order at the start.

```
##### Expected time complexity:
```
 The expected time complexity is O(n).

```
##### Constraints:
```
1 ≤ n ≤ 10^6
0 ≤ arr[i] ≤ 10^9

Time limit: 1 sec

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-30T14:32:02.423Z  

```py
def moveZeros(n: int,  a: [int]) -> [int]:
    # Write your code here.
    j=-1
    for i in range(n):
        if a[i]==0:
            j=i
            break
    
    if j==-1:
        return a 

    for i in range(j+1,n):
        if a[i]!=0:
            a[i],a[j]=a[j],a[i]
            j+=1
    
    return a
    pass
```

---

[View on Coding Ninjas](https://www.naukri.com/code360/problems/ninja-and-the-zero-s_6581958?interviewProblemRedirection=true&search=move&leftPanelTabValue=SUBMISSION)