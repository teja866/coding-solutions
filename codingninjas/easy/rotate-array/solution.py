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