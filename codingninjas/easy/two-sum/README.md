# Two Sum

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

# Two Sum
Easy
0/40
Average time to solve is 10m
Contributed by
Sounak
1754 upvotes
Asked in companies
## Problem statement
Send feedback

You are given an array of integers 'ARR' of length 'N' and an integer Target. Your task is to return all pairs of elements such that they add up to Target.

Note:

```
We cannot use the element at a given index twice.

```

Follow Up:

```
Try to do this problem in O(N) time complexity. 

```
Detailed explanation (Input/output format, Notes, Images)
 **Constraints:** ```
1 ≤ n ≤ 105
1 ≤ arr[i] ≤ 105

Where 'T' denotes the number of test cases, 'N' represents the size of the array, 'TARGET' represents the sum required, and 'ARR[i]' represents array elements.

Time Limit: 1 sec.

```
 **Sample Input 1 :** ```
2
4 9
2 7 11 13
5 1
1 -1 -1 2 2

``` **Sample Output 1:** ```
2 7
-1 2
-1 2

``` **Explanation for Sample 1:** ```
For the first test case, we can see that the sum of 2 and 7 is equal to 9 and it is the only valid pair.

For the second test case, there are two valid pairs (-1,2) and (-1,2), which add up to 1.

``` **Sample Input 2 :** ```
1
4 16
2 7 11 13

``` **Sample Output 2 :** ```
-1 -1

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-16T08:01:49.367Z  

```py
def twoSum(arr, target, n):
    # Write your code here.
    arr.sort()
    left=0
    right=n-1
    ans=[]
    while left<right:
        s=arr[left]+arr[right]
        if s==target:
            ans.append([arr[left],arr[right]])
            left+=1
            right-=1
        elif s<target:
            left+=1
        else:
            right-=1
    if len(ans)==0:
        return [[-1,-1]]
    return ans
    pass

def takeInput() :

    n, tar = map(int, input().strip().split(" "))
    arr = list(map(int, input().strip().split(" ")))
    return n, tar, arr

def printAns(ans):
    for i in ans:
        if i[0] < i[1]:
            print('{} {}'.format(i[0], i[1]))
        else:
            print('{} {}'.format(i[1], i[0]))

t = int(input().strip())
for i in range(t) :

    n, target, arr = takeInput()

    ans = twoSum(arr, target, n)
    printAns(ans)
```

---

[View on Coding Ninjas](https://www.naukri.com/code360/problems/two-sum_839653?interviewProblemRedirection=true&leftPanelTabValue=SUBMISSION)