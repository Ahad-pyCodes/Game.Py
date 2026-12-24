import random

score = 0
total = 5

for number in range(1, total + 1):
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    answer = input(f"Question {number}: {a} x {b} = ")

    if answer.strip() == str(a * b):
        score += 1
        print("Correct!")
    else:
        print("Wrong. The answer is", a * b)

print(f"You scored {score} out of {total}.")
