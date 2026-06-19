# STONE PAPER SCISSOR MINI PROJECT
import random

print("WELCOME TO STONE PARER SCISSOR GAME")
print("Choices: stone,paper,scissor")

user_choice=input("Enter your choice:").lower()

choices=["stone","paper","scissor"]
computer_choice=random.choice(choices)

print("YOU CHOSE:{user_choice}")
print("COMPUTER CHOSE:{computer_choice}")

if user_choice==computer_choice:
    print("It's a tie!!!")

elif user_choice=="stone":
    if computer_choice=="scissor":
        print("YOU WIN!! STONE BREAKS SCISSOR")
    else:
        print("YOU LOSE!! PAPER COVERS STONE")

elif user_choice=="paper":
    if computer_choice=="stone":
        print("YOU WIN!! PAPER COVER STONE")
    else:
        print("YOU LOSE!! SCISSOR CUTS PAPER")

elif user_choice=="scissor":
    if computer_choice=="paper":
        print("YOU WIN!! SCISSOR CUTS PAPER")
    else:
        print("YOU LOSE!! STONE BREAKS SCISSOR")


else:
    print("Inavlid choice! please choose stone,paper,scissor:")


