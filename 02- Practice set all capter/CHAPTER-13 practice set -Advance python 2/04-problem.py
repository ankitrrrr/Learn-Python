# Write a program to filter a lists of number which are divisible of 5.
def divisible5(n):
    if(n%5==0):
        return True
    return False

a=[1,2,34243,53,21545762363,5,546,45,55,65]
f=list(filter(divisible5,a))
print(f)