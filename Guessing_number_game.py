import random

# The computer picks a secret number from 1 to 100
secret = random.randint(1, 100)
attempts = 0

print("Welcome to the Number Guessing Game!")
print("I am thinking of a number from 1 to 100.")

# Keep asking until the player guesses it
while True:
    text = input("Your guess: ")

    # Check that the player typed a whole number
    try:
        guess = int(text)
    except ValueError:
        print("Please type a whole number.")
        continue

    attempts += 1

    if guess < secret:
        print("Too low!")
    elif guess > secret:
        print("Too high!")
    else:
        print(f"Correct! You got it in {attempts} attempts.")
        break