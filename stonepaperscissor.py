import random

user_wins=0
computer_wins=0

options=["rock","paper","scissors"]







while True:


    user_input=input("Please select Rock,Paper or Scissors.To quit press(Q):").lower()

    if (user_input=="q"):
        print("goodbye!")
        break

    if (user_input not in options):
        print("please type a valid option")
        continue

    random_number=random.randint(0,2)

    computer_input=options[random_number]


    if (user_input=="rock" and computer_input=="rock"):
        print("tie")
        print("computer:",computer_input,"you:",user_input)
        user_wins+=0
        computer_wins+=0


    if (user_input=="rock" and computer_input=="paper"):
        print("you lost")
        print("computer:",computer_input,"you:",user_input)
        user_wins+=0
        computer_wins+=1


    if (user_input=="rock" and computer_input=="scissors"):
        print("you won")
        print("computer:",computer_input,"you:",user_input)
        user_wins+=1
        computer_wins+=0


    if (user_input=="paper" and computer_input=="scissors"):
        print("computer:",computer_input,"you:",user_input)
        print("you lost")
        user_wins+=0
        computer_wins+=1
  

    if (user_input=="paper" and computer_input=="paper"):
        print("computer:",computer_input,"you:",user_input)
        print("tie")
        user_wins+=0
        computer_wins+=0


    if (user_input=="paper" and computer_input=="rock"):
        print("computer:",computer_input,"you:",user_input)
        print("you won")
        user_wins+=1
        computer_wins+=0


    if (user_input=="scissors" and computer_input=="scissors"):
        print("computer:",computer_input,"you:",user_input)
        print("tie")
        user_wins+=0
        computer_wins+=0


    if (user_input=="scissors" and computer_input=="rock"):
        print("computer:",computer_input,"you:",user_input)
        print("you lost")
        user_wins+=0
        computer_wins+=1


    if (user_input=="scissors" and computer_input=="paper"):
        print("computer:",computer_input,"you:",user_input)
        print("you won")
        user_wins+=1
        computer_wins+=0


    while True:
        ask=input("press (C) to continue press (S) to see score:").lower()    
        
        if(ask=="c"):
            break
        if(ask=="s"):
            print("computer scored",computer_wins)
            print("you scored",user_wins)
            break

        print("please enter a valid input")  
        
    


   




if (computer_wins>user_wins):
    print("You lost, better luck next time :(")
    print("computer scored:",computer_wins,"you scored:",user_wins)

if (computer_wins<user_wins):
    print("CONGRATULATIONS!,you won the match :)")
    print("computer scored:",computer_wins,"you scored:",user_wins)

if computer_wins==user_wins:
    print("The match was a tie,please start a new match")
    print("computer scored:",computer_wins,"you scored:",user_wins)
