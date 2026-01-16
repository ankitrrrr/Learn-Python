# Write a program to find out whether a file is identical &  matches the content of another file.

with open ("log.txt") as f:
    content1=f.read()

with open("file.txt") as f:
    content2=f.read()
if(content1==content2):
    print("yes both the file are identical ")
else:
    print("No both the file are not identcal")