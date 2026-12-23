# cook your dish here
t=int(input())
for _ in range(t):
    n=int(input())
    s=input().strip()
    cnt=0
    if s[0]=='1':
        cnt+=1 
    else:
        cnt=0
    for i in range(1,n):
        if s[i-1]=='1' and s[i]=='1':
            cnt+=2
        elif s[i-1]=='0' and s[i]=='1':
            cnt+=1 
        cnt+=0
    print(cnt)