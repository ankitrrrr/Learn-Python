# Write a program to display a/b where a and b ae integers. If b=0, display infinite by handling the ‘ZeroDiviionError’

try:
    a=int(input("Enter a :"))
    b=int(input("Enter  b:"))
    print(a/b)
except ZeroDivisionError as v :
    print("Infinite")