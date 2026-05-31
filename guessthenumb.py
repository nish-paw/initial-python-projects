import random

target=random.randint(1,100)


while True:
    userchoice=input("guess the number: or QUIT(Q):")
    if(userchoice=="Q"):
        print("You Quit the game")
        break


    userchoice=int(userchoice)
    if(userchoice==target):
        print("you have guessed the number correctly")
        break

    elif(userchoice>target):
        print("the number you guessed is greater than the actual number,please try again")

    else:
        print("the number you guessed is smaller than the actual number,please try again")

    
print("----------game over,congratulations--------")





   