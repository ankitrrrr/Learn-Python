#Write a program to accep marks of 5 students and displsy them in a sorted manner.
marks=[]

s1= int(input("Enter your marks:"))
marks.append(s1)
s2= int(input("Enter your marks:"))
marks.append(s2)
s3= int(input("Enter your marks:"))
marks.append(s3)
s4= int(input("Enter your marks:"))
marks.append(s4)
s5= int(input("Enter your marks:"))
marks.append(s5)

marks.sort()
print(marks);
