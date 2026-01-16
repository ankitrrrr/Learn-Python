# Write a program to calculate the grade of a student from his marks from the following scheme:
# 90-100=>Excillent
# 80-90=>A               50-60=>D
# 70-80=>B               <50  =>fail
# 60-70=>C

marks=int(input("Enter your marks:"))

if(marks<=100 and marks>=90):
    grade="excillent"

elif(marks<90 and marks>=80):
    grade="A"

elif(marks<80 and marks>=70):
    grade="B"

elif(marks<70 and marks>=60):
    grade="C"

elif(marks<50 and marks>=0):
    grade="D"

else:
    print("fail better luck next time ")

print("Your grade is : ",grade)