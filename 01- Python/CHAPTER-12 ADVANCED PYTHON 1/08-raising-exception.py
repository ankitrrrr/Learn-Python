'''

a=int(input("Enter first number :"))
b=int(input("Enter second number :"))
print(f" The division a/b  is {a/b} ")


# agar ham kisi bhi number se 0ko divide kerte hai to error aata hai python me 
# is error ko handle kerne ke liye ham use kerte hai raise valueEoor 

'''

a=int(input("Enter first number :"))
b=int(input("Enter second number :"))

if(b==0):
    raise ZeroDivisionError("hey our program is not meant to divide number by zaro")
else:
    print(f" The division a/b  is {a/b} ")

