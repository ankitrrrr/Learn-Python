# We all have play snake , water gun game in our childhood. If you haven,t 
# google the rules of this games and write a python program
#  capable of playing this game with the user.
import random
'''
1 for snake 
-1 for water 
0 for gun

'''
computer= random.choice([-1,0,1])
youstr=input("Enter your choice :")
youDict={"s": 1, "w":-1,"g":0}
reverseDict={1:"Snake",-1:"Water",0:"Gun"}

you=youDict[youstr]

#By now we have two number (varaible), you and computer

print(f"You choose {reverseDict[you]}\nComputer choose {reverseDict[computer]}")

if(computer==you):
    print("Its a draw")

else:
    if(computer==-1 and you==1):
     print("you win!")

    elif(computer==-1 and you==1):
     print("You lose!")

    elif(computer==1 and you==-1):
     print("you lose!")

    elif(computer==1 and you==0):
     print("You Win!")

    elif(computer==1 and you==-1):
     print("you Win!")

    elif(computer==1 and you==0):
      print("You lose!")

    else:
      print("Something went wrong")


