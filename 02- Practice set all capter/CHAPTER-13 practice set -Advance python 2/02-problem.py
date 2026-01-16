#Write a program to input name, marks and phone number of a student and format it using the format function like below.
name=input("Enter name :")
marks=input("Enter marks :")
phone=input("Enter phone number :")

s="The name of the student id {}, his ,marks are {} and phone number is {}" .format(name,marks,phone)
print(s)