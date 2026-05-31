print("Hello,let's play computer quiz")

playing=input("to start the game press (Y):").upper()

correct=0
incorrect=0

if (playing=="Y"):
    print("let's start with the first question :)")

else:
    print("The game was quit :(")
    quit()

answer1=input("what is capital of India?:")

if (answer1=="Delhi" or answer1=="delhi"):
    print("congratulations the answer was correct :)")
    correct+=1

else:
    print("sorry!,the answer is incorrect")
    incorrect+=1


answer2=input("what is national animal of India?:")

if (answer2=="Tiger" or answer2=="tiger"):
    print("congratulations the answer was correct :)")
    correct+=1

else:
    print("sorry!,the answer is incorrect")
    incorrect+=1

#using .lower()

answer3=input("what is the national bird of India?:")

if (answer3.lower()=="peacock"):     #now no matter what case of letter user inputs,everything will be converted into lowercase
    print("congratulations the answer was correct :)")
    correct+=1

else:
    print("sorry!,the answer is incorrect")
    incorrect+=1


print("congratulations, you have completed the game")
print("you answered",correct,"/3 questions correctly")
print("your final score is",correct*4-incorrect)
