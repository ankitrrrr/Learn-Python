# Write a python function to convert inches to centimeter(cm)
def inch_to_cm(inch):
    return inch * 2.54
n=int(input("Enter a number: "))
print(f"The corresponding value in cms is {inch_to_cm(n)}")
