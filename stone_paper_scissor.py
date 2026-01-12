import random

user_point=0
computer_point=0

choices=["rock","paper","scissor"]

while True:
    print("\nrock - paper - scissor")
    user_choice=input("enter rock , paper or scissor:").lower()

    if user_choice not in choices:
        print("invalid choice")
        continue

    computer_choice=random.choice(choices)

    print("your choice=",user_choice,"|computer choice=",computer_choice)

    if user_choice==computer_choice:
        print("Result:It's Tie")

    elif(user_choice=="rock" and computer_choice=="scissor" or user_choice=="paper" and computer_choice=="stone" or user_choice=="scissor" and computer_choice=="paper"):
        print("Result:you win!")
        user_point+=1

    else:
        print("Result=you lose!")
        computer_point+=1

    print("score\nyou=",user_point,"\ncomputer=",computer_point)

    play_again=input("Do you want to play again (Yes/No):")

    if play_again != "yes":
        print("thanks for playing!")
        break
