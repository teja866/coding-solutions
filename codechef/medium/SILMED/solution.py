# cook your dish here
a,b,c=map(int,input().split())
if (a>=b and a<=c) or (a>=c and a<=b):
    second=a 
elif (b>=a and b<=c) or (b>=c and b<=a):
    second=b
else:
    second=c
    
print(second)
    