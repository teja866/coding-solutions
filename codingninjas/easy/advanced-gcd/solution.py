import sys
sys.setrecursionlimit(10**7)
import math

def primeNumbersTillN(N):
    # Write your code here
    
    pass

    














#   taking input using fast I/O
def takeInput() :
    n = int(input().strip())
    return n

def printAns(ans):
    for i in ans:
        print(i, end = ' ')

#   main
n = takeInput()
ans = primeNumbersTillN(n)
printAns(ans)