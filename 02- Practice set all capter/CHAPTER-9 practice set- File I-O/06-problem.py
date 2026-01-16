#Write a program to mine a log file and find out wheaher it contains pythons.

with open("log.txt") as f:
    content=f.read()
if("python" in content):
    print("Yes python is present in this log.txt")
else:
    print("No python is not present in this lo.txt")