

import art
import random
print(art.logo)

random_integer = random.randint(1, 100)
print(random_integer)
def easy():
    guesses_left = 10
    for i in range(0,11):
        if guesses_left == 0:
            print("You've run out of guesses. Refresh the page to run again")
            break
        if 10>guesses_left>0:
            print("Guess again.")
        print(f" You have ", guesses_left, " attempts remaining to guess the number.")
        guesses_left = guesses_left - 1
        guess = int(input("Make a guess:"))
        if guess == random_integer:
            print(f"You won! You guessed the right number. And the answer is" ,random_integer)
            break
        elif guess < random_integer:
            print(f"Too low!")
        elif guess > random_integer:
            print(f"Too high!")

def hard():
    guesses_left = 5
    for i in range(0,6):
        if guesses_left == 0:
            print("You've run out of guesses. You lost :( ")
            break
        if 10>guesses_left>0:
            print("Guess again.")
        print(f" You have ", guesses_left, " attempts remaining to guess the number.")
        guesses_left = guesses_left - 1
        guess = int(input("Make a guess:"))
        if guess == random_integer:
            print(f"You won! You guessed the right number. And the answer is" ,random_integer)
            break
        elif guess < random_integer:
            print(f"Too low!")
        elif guess > random_integer:
            print(f"Too high!")


print("Welcome to the Number Guessing Game!")
print("I am thinking of a number between 1 and 100.")
difficulty = input("Choose a difficuty : type 'easy' or 'hard': ")
if difficulty == "easy":
    easy()
elif difficulty == "hard":
    hard()

print("Thank you for playing!")
print("If you want to restart the game, Please Refresh the page")
