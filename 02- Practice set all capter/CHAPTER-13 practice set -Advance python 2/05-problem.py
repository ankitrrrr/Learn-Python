#Write a program to find a maximum of the number in a list using a reduce function
from functools import reduce

l=[111,2,65,53,365,65,75,45,55]

def greater(a,b):
    if(a>b):
        return a 
    return b

print(reduce(greater,l))
