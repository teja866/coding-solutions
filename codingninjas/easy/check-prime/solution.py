import math
def check_prime_optimised(n):
    # Write your code logic here !!
    # Try to submit your code in O(?n) complexity 
    cnt=0
    for i in range(1,int(math.sqrt(n))+1):
        if n%i==0:
            cnt+=1
            if n//i!=i:
                cnt+=1
    return cnt==2
