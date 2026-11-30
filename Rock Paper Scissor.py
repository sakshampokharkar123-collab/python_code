import random

choices = ["rock", "paper", "scissors"]

user_choice = input("Enter rock, paper, or scissors: ").lower()
computer_choice = random.choice(choices)

print("Computer chose:", computer_choice)

if user_choice == computer_choice:
    print("It's a tie!")
elif user_choice == "rock" and computer_choice == "scissors":
    print("You win!")
elif user_choice == "paper" and computer_choice == "rock":
    print("You win!")
elif user_choice == "scissors" and computer_choice == "paper":
    print("You win!")
elif user_choice in choices:
    print("Computer wins!")
else:
    print("Invalid choice. Please type rock, paper, or scissors.")












    import random

    print("Welcome to Rock-Paper-Scissor!\n")
    print("Winning Rules:")
    print("Rock vs Paper -> Paper wins")
    print("Rock vs scissor -> Rock wins")
    print("Paper vs scissors -> Scissors wins\n")

    print("Choose an option: \n1.Rock \n2.Paper \n3.Scissors \n4.Quit")

    ch = int(input("Enter your choice : "))
    print("user choice == ", ch)

    comp_ch = random.randint(1,3)
    print("comp choice == ", comp_ch)

    if(ch == 1 and comp == 2):
        print("Computer wins ")
    elif (ch == 3 and comp_ch == 1):
        print("Computer wins ")
    elif(ch == 1 and comp_ch ==3):
        print("Computer wins ")        