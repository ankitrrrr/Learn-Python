#Module  
#A module is a file containing code written bt somebody else 
#usually which can be imported and uses in our program 

#eg-pip install pyjokes 

import pyjokes
print("printing jokes.......")
joke=pyjokes.get_joke()
print(joke)
