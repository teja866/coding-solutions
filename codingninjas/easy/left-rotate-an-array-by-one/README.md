# Left Rotate an Array by One

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

# Left Rotate an Array by One
Easy
0/40
Average time to solve is 25m
Contributed by
Akhilesh
316 upvotes
Asked in companies
## Problem statement
Send feedback

Given an array ***'arr'** *containing ***'n'*** elements, rotate this array left once and return it.

Rotating the array left by one means shifting all elements by one place to the left and moving the first element to the last position in the array.

 **Example:** ```
Input: 'a' = 5, 'arr' = [1, 2, 3, 4, 5]

Output: [2, 3, 4, 5, 1]

Explanation: We moved the 2nd element to the 1st position, and 3rd element to the 2nd position, and 4th element to the 3rd position, and the 5th element to the 4th position, and move the 1st element to the 5th position.

```
Detailed explanation (Input/output format, Notes, Images)
##### Sample input 1:
```
4
5 7 3 2 

```
##### Sample output 1:
```
7 3 2 5

```
##### Explanation of sample input 1:
```
Move the first element to the last and rest all the elements to the left.

```
##### Sample input 2:
```
5
4 0 3 2 5 

```
##### Sample output 2:
```
0 3 2 5 4

```
##### Explanation of sample input 2:
```
Same as sample input 1, Move the first element to the last and rest all the elements to the left

```
##### Expected time complexity:
```
O(n), Where ‘n’ is the size of an input array ‘arr’.

```
##### Constraints :
```
1 <= 'n' <= 10^5
1 <= 'arr[i] <= 10^9

Time Limit: 1 sec

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-30T14:33:24.496Z  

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

[View on Coding Ninjas](https://www.naukri.com/code360/problems/left-rotate-an-array-by-one_5026278?interviewProblemRedirection=true&search=left%20rotate&leftPanelTabValue=SUBMISSION)