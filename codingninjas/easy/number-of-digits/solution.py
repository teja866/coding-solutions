from itertools import product
from typing import *
    
def countDigit(x: int) -> int:

    ans = 0;
    while x != 0:
        ans += 1
        x = x // 10
    return ans