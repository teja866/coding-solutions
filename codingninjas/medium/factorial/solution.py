#Your code goes here
def factorail(n):
    if n==0:
        return 1
    return n*factorail(n-1)

n=int(input())
if n<0:
    print("Error")
else:
    a=factorail(n)
    print(a)