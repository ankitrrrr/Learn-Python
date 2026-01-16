# Write a program to rename a fil“renamed_by_python.txt”

with open("old.txt") as f:
    content=f.read()

with open("renamed_by_python.txt","w") as f:
    f.write(content)