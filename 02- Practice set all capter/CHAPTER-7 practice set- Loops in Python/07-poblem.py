'''
Write a program to print the following star pattern
   *
  ***
 *****  for n=3
'''

n= int(input("Enter a number :"))
for i in range(1,n+1):
    print(" "*(n-i), end="")
    print("*"* (2*i-1),end="")# end=""(print keyword by default new line deta h
    print("")                          # to end lagane se new line nhi aata hai)
