marks={
    "name":"Ankit",
    "from":"india",
    "marks":[92,98,96]
}
print(marks.items()) # all the item are print from the output 
print(marks.keys())   # only right side of the data are print in the output because this is the key value 
marks.update({"name":"payal"})  # name are update before update name is Ankit and after update name is payal 
print(marks)     

value=marks.pop('from',0) #The key to remove from the dictionary.
print(value)