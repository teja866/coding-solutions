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