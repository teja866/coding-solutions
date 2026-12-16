# Number of Digits

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Practice number of digits coding problem. Make use of appropriate data structures & algorithms to optimize your solution for time & space complexity &...

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-16T13:06:44.336Z  

```py
from itertools import product
from typing import *
    
def countDigit(x: int) -> int:

    ans = 0;
    while x != 0:
        ans += 1
        x = x // 10
    return ans
```

---

[View on Coding Ninjas](https://www.naukri.com/code360/problems/number-of-digits_4538242?resumeRedirection=true&leftPanelTabValue=SUBMISSION)