# Write a program to fill in a letter template given below with name and date .
letter='''
Dear <|Name|>,
Your are selected !
<|Date|>
'''

print(letter.replace("<|Name|>","Ankit").replace("<|Date|>","24 september 2022"))