# Ques 3: A spam comment is defined as a text containing following keywords:
# “Makes a lot of money” , “Buy now” , “subscribe this” , “click this”. Write a program to detect this program.

p1="Makes a lot of money"
p2="buy now"
p3="subscribe this"
p4="click this"

message=input("enter your comments :")

if((p1 in message) or (p2 in message) or (p3 in message) or(p4 in message)):
    print("this comments is spam")
else:
    print("This comments is not a spam")