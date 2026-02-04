import random 

options =["scissors","paper","rock"]
running=True
while running:
    computer=random.choice(options)

    player=None

    while player not in options:

        player = input("Enter a option(scissors,rock,paper):")
        

    print(f"Player: {player}")
    print(f"Computer: {computer}")

    if player==computer:
        print("It's a Tie")
    elif player=="rock" and computer=="scissors":
        print("It's a win!")
    elif player=="paper" and computer=="rock":
        print("It's a win!")
    elif player=="scissors" and computer=="paper":
        print("It's a win!")
    else:
        print("You lost!")

    if not input("Play again (y/n):").lower()=="y":
        running=False
        print("Thanks for playing!")

