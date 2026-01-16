#map example 
#(ek funcion agar sare elements ke liye ek baar me chalana ho)
from functools import reduce

l=[1,2,3,4,5]
square=lambda x : x * x

sqList=map(square,l)
print(list(sqList))

#Filter example
def even(n):
    if(n%2==0):
        return True
    return False
onlyEven=filter(even,l)
print(list(onlyEven))

#reduce example

def sum(a,b):
    return a+b
print(reduce(sum,l))