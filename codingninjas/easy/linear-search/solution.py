from os import *
from sys import *
from collections import *
from math import *

def linearSearch(a, x):
    # Write your code here.
    for i in range(len(a)):
        if a[i]==x:
            return i 
    return -1