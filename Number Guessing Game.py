
import random

def number_guessing_game():
    print("Welcome to the Number Guessing Game! ")
    print("I have chosen a number between 1 and 10.")
    print("Try to guess it in as few attempts as possible!\n")

    number_to_guess = random.randint(1, 10)
    attempts = 0
    score = 10 

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1
            score -= 5  

            if guess < number_to_guess:
                print("Too low! Try again.\n")
            elif guess > number_to_guess:
                print("Too high! Try again.\n")
            else:
                print(f"Congratulations! You guessed it in {attempts} attempts.")
                print(f"Your final score is: {score}")
                break
        except ValueError:
            print("Please enter a valid number.")

number_guessing_game()
