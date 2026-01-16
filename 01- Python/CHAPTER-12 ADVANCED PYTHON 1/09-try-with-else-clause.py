'''TRY WITH ELSEE CLAUSE 

Sometimes we want to runa piece of code when try was successfully 
'''
try:
    a=int(input("Enter a number :"))
    print(a)

except Exception as e:
    print(e)

else:
    print("I am inside else")