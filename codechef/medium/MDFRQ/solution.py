# cook your dish here
t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    
    cnt=[0]*11
    for num in a:
        cnt[num]+=1 
    
    freq=[0]*(n+1)
    
    for i in cnt:
        if i>0:
            freq[i]+=1 
    max_freq=max(freq)
    
    for i in range(1,n+1):
        if freq[i]==max_freq:
            print(i)
            break