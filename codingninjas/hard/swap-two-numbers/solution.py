from typing import List

def swapNumber(a:list,  b: list) -> None:
    # write your code here
    temp=a
    a=b
    b=temp
    return [a,b]