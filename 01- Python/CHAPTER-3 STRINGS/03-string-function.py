# 1>Len fun :this function retuns the length of the string 
name="Ankit"
print(len(name))

#2>String.endsWith :This function_tells whether the variable string ends with the string “kit” or not. If string is “Ankit”, it returns true for  “kit” since Ankit ends with kit.


name="Ankit"
print(name.endswith("kit"))

#3>String.startWith

name="Ankit"
print(name.startswith("An"))

#4>captalize

name="ankit"
print(name.capitalize())

#5>string.count("c")

string="ankitankianan"
count=string.count("a")
print(count)

#6>string .find(word)- this function find a word and return the index of first occurence of that word in the string 

s="hello world" 
index=s.find("world")
print(index)

#7>string.replace:(old word, new word)-This function replace the old word with new word in the entire string.
s="hello world"
replace_string=s.replace("world","Python")
print(replace_string)