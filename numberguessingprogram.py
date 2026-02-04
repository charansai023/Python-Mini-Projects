import random

lowest_num=0
highest_num=99
number =random.randint(lowest_num,highest_num)
guesses=[]
is_running =True

print("Number Guessing Program")
print(f"Select any number between {lowest_num} and {highest_num}")

while is_running:
    guess=input("Enter a number between 0 to 99:")


    if guess.isdigit():
        guess =int(guess)
        guesses.append(guess)

        if guess<lowest_num or guess>highest_num:
            print("The given number is out of range")
        elif guess<number:
            print("Too low!Try again!")
        elif guess>number:
            print("Too high!Try again!")
        else:
            print(f"CORRECT! the answer was {number}")
            print(f"The list of guesses is:",end=" ")
            for g in guesses:
                print(g,end=" ")
            is_running=False
    
        

    else:
        print("Invalid Guess")
        print("Please enter a number between {low} and {high} ")


  