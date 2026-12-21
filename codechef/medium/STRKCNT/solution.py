# cook your dish here
t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    b=list(map(int,input().split()))
    
    a_streak=0
    b_streak=0
    a_count=0
    b_count=0
    
    for i in range(n):
        if a[i]>0:
            a_count+=1
        else:
            a_count=0
            
        if b[i]>0:
            b_count+=1
        else:
            b_count=0
            
        a_streak=max(a_streak,a_count)
        b_streak=max(b_streak,b_count)
        
    if a_streak>b_streak:
        print("TARA")
    elif b_streak>a_streak:
        print("NEEL")
    else:
        print("DRAW")