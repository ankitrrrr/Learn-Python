import random

#geanerate a random number between 1 and hundred 

random_number=random.randint(1,100)

print("Welcomet to the Number guessing game!")
print("i am thinking of a number between 1 and 100.")

attempts=0
while True:
    guess=int(input("Enter yoyr guess number :"))
    attempts +=1

    if guess<random_number:
        print("Too low! Try Again.")
    elif guess>random_number:
        print("Too High! try again")
    else:
        print(f"Congratulations! you guesses it in {attempts} tries.")
        break
