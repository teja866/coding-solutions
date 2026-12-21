# cook your dish here
x,y,t,d=map(int,input().split())
chef=x*t 
bus=d+y*t  
print("Yes" if chef>=bus else "No")