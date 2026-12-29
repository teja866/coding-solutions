# Rotate array

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

# Rotate array
Easy
0/40
Average time to solve is 25m
Contributed by
Yash
938 upvotes
Asked in companies
## Problem statement
Send feedback

Given an array ***'arr'** *with ***'n'*** elements, the task is to rotate the array to the left by ***'k'** * steps, where 'k' is non-negative.

 **Example:** ```
'arr '= [1,2,3,4,5]
'k' = 1 rotated array = [2,3,4,5,1]
'k' = 2 rotated array = [3,4,5,1,2]
'k' = 3 rotated array = [4,5,1,2,3] and so on.

```
Detailed explanation (Input/output format, Notes, Images)
##### Sample Input 1:
```
8
7 5 2 11 2 43 1 1
2

```
##### Sample Output 1:
```
2 11 2 43 1 1 7 5

```
##### Explanation of Sample Input 1:
```
Rotate 1 steps to the left: 5 2 11 2 43 1 1 7
Rotate 2 steps to the left: 2 11 2 43 1 1 7 5

```
##### Sample Input 2:
```
4
5 6 7 8
3

```
##### Sample Output 2:
```
8 5 6 7

```
##### Explanation of Sample Input 2:
```
Rotate 1 steps to the left: 6 7 8 5
Rotate 2 steps to the left: 7 8 5 6
Rotate 2 steps to the left: 8 5 6 7

```
##### Expected Time Complexity:
```
O(n), where ‘n’ is the size of the array ‘arr’ and ‘k’ is the number of rotations.

```
##### Constraints:
```
1 <= 'n' <= 10^3
1 <= 'arr'[i] <= 10^9
1 <= 'k' < 'n'

```

##### Hints:
```
1. For an index ‘i’, find where it lands after k swaps.
2. When performing rotation once observe how the positions of all elements change.

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-29T05:14:06.506Z  

```py
def rotateArray(arr: list, k: int) -> list:
    # Write your code here.
    n=len(arr)
    k=k%n
    temp=[]
    for i in range(k):
        temp.append(arr[i])
    for i in range(k,n):
        arr[i-k]=arr[i]
    for i in range(n-k,n):
        arr[i]=temp[i-(n-k)]
    return arr
    pass
```

---

[View on Coding Ninjas](https://www.naukri.com/code360/problems/rotate-array_1230543?interviewProblemRedirection=true&search=rotate&leftPanelTabValue=SUBMISSION)