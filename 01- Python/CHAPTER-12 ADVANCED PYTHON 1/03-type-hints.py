#TYPES HINTS 

from typing import list, tuple, Dict, Union

# list of integer
number: list[int]=[1,2,3,4,5,6]

#tuple of a string and an integer 
person:tuple[str,int]=("Alice" , 20 )

# Dictionary with string keys and integer value 
scores:Dict[str,int]={"Ankit":22 , "payal" :19}

# union types for variables that can hold multiple types
# union ka matlab basiccally ek string ya fir int bhi ho sakta hai 
identifier:Union[int,str]="HOF556"
identifier=123456  # also valid 