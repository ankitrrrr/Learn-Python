a=int(input("Enter your age: "))

# IF ELIF ELSE LADDER
if(a>18):
    print("you are above the age of consent")
    print("Good for you")

elif(a<0):
    print("You are entering an invalid negative age ")

elif(a==0):
    print("You are entering 0 which is not a valif age")
#--- if statement ke baad jo space chutta hai usko ham python
# ke language me indentation bolte hai
else:
    print("you are below the age of consent")

print("End of the program")

