# cook your dish here
x,y,t,d=map(int,input().split())
c=x*t 
b=d+y*t  
print("Yes" if c>=b else "No")