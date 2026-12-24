import random

choices = ["rock", "paper", "scissors"]
# Each key beats its value
beats = {"rock": "scissors", "paper": "rock", "scissors": "paper"}
you, computer = 0, 0

print("First to 3 points wins!")

while you < 3 and computer < 3:
    pick = input("rock, paper or scissors? ").lower().strip()
    if pick not in choices:
        print("Please type rock, paper or scissors.")
        continue

    other = random.choice(choices)
    print("Computer chose", other)

    if pick == other:
        print("Draw!")
    elif beats[pick] == other:
        you += 1
        print("You win this round!")
    else:
        computer += 1
        print("Computer wins this round!")
    print(f"Score: you {you}, computer {computer}")

print("You won the game!" if you == 3 else "Computer won the game.")
