# Ques:Write a program to greet all the person name stored in a list ‘l’ and which start S.

l=["Ankit" , "Subham" , "Ankita" , "Rahul" , "Subhi" , "Sohan"]

for name in l:
    if(name.startswith("S")):
        print(f"hello {name}")