# cook your dish here
t=int(input())
for _ in range(t):
    n,x=map(int,input().split())
    a=list(map(int,input().split()))
    total=x-sum(a)
    unique=set()
    duplicate=set()
    for i in range(n):
        if a[i] not in unique:
            unique.add(a[i])
        else:
            duplicate.add(a[i])
    
    if total in duplicate:
        print("NO")
    else:
        print("YES")