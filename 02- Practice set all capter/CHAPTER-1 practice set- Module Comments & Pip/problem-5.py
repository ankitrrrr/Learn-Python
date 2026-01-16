# label the program written in problem 4 with comments 
import os 

#Specify the directory you want to list 
directory_path='/new foldefr'


#list all files and directories in the specified path
contents=os.listdir(directory_path)

#prints the contents of the directory
print(contents)