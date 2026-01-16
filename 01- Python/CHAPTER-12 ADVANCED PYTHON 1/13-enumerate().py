 #The ‘enumerate’ function adds counter to an iterable and returns it 
# l=[3,5,12,45]
# index=0
# for item in l:
#     print(f"The item number at index {index} is {item}")
#     index+=1

#THIS CAN BE SIMPLIFIED BY ENUMERATE FUNCTION
l=[3,5,12,45]
for index, item in enumerate(l):
    print(f"The item number at index {index} is {item}")